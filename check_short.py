#!/usr/bin/env python3
"""YouTube Shorts teknik ön kontrolü.

Dışa aktarılmış bir video dosyasını shorts_spec.yaml değerlerine göre denetler:
çözünürlük, kare hızı, süre, ses seviyesi (LUFS), konuşma boşlukları, görsel değişim
ritmi, açılış hareketi, döngü uyumu ve (isteğe bağlı) başlık/hashtag.

Bu araç algoritma sonucunu garanti etmez; yalnızca ölçülebilir teknik eksikleri bulur.
İçerik kalitesi (hook'un gücü, hikâye, doğruluk) ölçülmez.

Gereksinimler: ffmpeg, ffprobe, Python 3.8+, PyYAML (pip install pyyaml)

Kullanım:
    python3 check_short.py video.mp4
    python3 check_short.py video.mp4 --title "Başlık" --description "Metin #futbol #rekor"
    python3 check_short.py video.mp4 --overlay guvenli_alan.png --at 2.0
    python3 check_short.py video.mp4 --json
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML gerekli: pip install pyyaml")

DEFAULT_SPEC = Path(__file__).with_name("shorts_spec.yaml")
PASS, WARN, FAIL, INFO = "PASS", "WARN", "FAIL", "INFO"


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def need_tools():
    missing = [t for t in ("ffmpeg", "ffprobe") if not shutil.which(t)]
    if missing:
        sys.exit("Eksik araç: " + ", ".join(missing))


def probe(path):
    r = run(["ffprobe", "-v", "error", "-print_format", "json",
             "-show_streams", "-show_format", str(path)])
    if r.returncode:
        sys.exit(f"ffprobe dosyayı okuyamadı: {r.stderr.strip()}")
    return json.loads(r.stdout)


def rate(s):
    try:
        n, d = s.split("/")
        return float(n) / float(d) if float(d) else 0.0
    except (ValueError, AttributeError):
        return 0.0


def stamp(t):
    return f"{t:.1f} sn"


def check_video(info, spec, out):
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if not v:
        out.append((FAIL, "video", "Video akışı yok."))
        return None, None
    w, h = int(v["width"]), int(v["height"])
    want_w, want_h = spec["video"]["width"], spec["video"]["height"]
    if (w, h) == (want_w, want_h):
        out.append((PASS, "çözünürlük", f"{w}x{h}"))
    elif abs(w / h - want_w / want_h) < 0.01:
        out.append((WARN, "çözünürlük", f"{w}x{h}: oran 9:16 ama {want_w}x{want_h} değil. Daha düşük çözünürlük kaliteyi düşürür."))
    else:
        out.append((FAIL, "çözünürlük", f"{w}x{h}: 9:16 dikey değil. {want_w}x{want_h} olarak dışa aktar."))

    fps, avg = rate(v.get("r_frame_rate")), rate(v.get("avg_frame_rate"))
    if fps and avg and abs(fps - avg) / fps > 0.01:
        out.append((WARN, "kare hızı", f"Değişken kare hızı (r={fps:.2f}, ort={avg:.2f}). Sabit kare hızıyla dışa aktar."))
    elif round(fps) in spec["video"]["allowed_fps"]:
        out.append((PASS, "kare hızı", f"{fps:.2f} fps, sabit"))
    else:
        out.append((WARN, "kare hızı", f"{fps:.2f} fps: beklenen değerler {spec['video']['allowed_fps']}"))

    dur = float(info["format"].get("duration") or v.get("duration") or 0)
    lo, hi = spec["video"]["recommended_duration_s"]
    if dur > spec["video"]["max_duration_s"]:
        out.append((FAIL, "süre", f"{dur:.1f} sn: Shorts sınırını aşıyor."))
    elif lo <= dur <= hi:
        out.append((PASS, "süre", f"{dur:.1f} sn (öneri aralığında)"))
    else:
        out.append((INFO, "süre", f"{dur:.1f} sn: öneri aralığı {lo}-{hi} sn. Zorunlu değil; kanalın verisiyle karşılaştır."))
    return v, dur


def check_audio(path, info, spec, out):
    if not any(s["codec_type"] == "audio" for s in info["streams"]):
        out.append((FAIL, "ses", "Ses akışı yok."))
        return
    a = spec["audio"]
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af",
             f"loudnorm=I={a['target_lufs']}:TP={a['max_true_peak_dbtp']}:LRA=11:print_format=json",
             "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if not m:
        out.append((WARN, "ses seviyesi", "Ses seviyesi ölçülemedi."))
        return
    d = json.loads(m.group(0))
    lufs, tp = float(d["input_i"]), float(d["input_tp"])
    diff = lufs - a["target_lufs"]
    if abs(diff) <= a["tolerance_lu"]:
        out.append((PASS, "ses seviyesi", f"{lufs:.1f} LUFS (hedef {a['target_lufs']})"))
    elif diff < 0:
        out.append((WARN, "ses seviyesi", f"{lufs:.1f} LUFS: hedefin altında. YouTube sessiz videoyu yükseltmez; sesi artır."))
    else:
        out.append((WARN, "ses seviyesi", f"{lufs:.1f} LUFS: hedefin üstünde. YouTube kısar ama dinamik kaybı ve bozulma riski var."))
    if tp > a["max_true_peak_dbtp"]:
        out.append((WARN, "true peak", f"{tp:.1f} dBTP: sınır {a['max_true_peak_dbtp']}. Limiter kullan."))
    else:
        out.append((PASS, "true peak", f"{tp:.1f} dBTP"))


def silences(path, spec, dur):
    s = spec["silence"]
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af",
             f"silencedetect=noise={s['noise_floor_db']}dB:d={s['min_detect_s']}", "-f", "null", "-"])
    found, start = [], None
    for line in r.stderr.splitlines():
        if "silence_start" in line:
            start = float(line.split("silence_start:")[1].strip())
        elif "silence_end" in line and start is not None:
            end = float(line.split("silence_end:")[1].split("|")[0].strip())
            found.append((max(start, 0.0), end))
            start = None
    if start is not None:
        found.append((max(start, 0.0), dur))
    return found


def check_silence(path, info, spec, dur, out):
    if not any(s["codec_type"] == "audio" for s in info["streams"]):
        return
    gaps = silences(path, spec, dur)
    hook = spec["hook"]
    lead = next((g for g in gaps if g[0] <= 0.05), None)
    if lead and lead[1] > hook["max_leading_silence_s"]:
        out.append((FAIL, "açılış sesi", f"İlk {lead[1]:.1f} sn sessiz. Hook açılışta duyulmalı."))
    else:
        out.append((PASS, "açılış sesi", "Açılışta sessizlik yok"))
    limit = spec["silence"]["max_gap_s"]
    bad = [g for g in gaps if g[1] - g[0] > limit and g[0] > 0.05]
    if bad:
        shown = ", ".join(f"{stamp(a)}-{stamp(b)}" for a, b in bad[:5])
        out.append((WARN, "ölü boşluk", f"{len(bad)} boşluk {limit} sn'den uzun: {shown}. Kes veya doldur (bilinçli bekleme hariç)."))
    else:
        out.append((PASS, "ölü boşluk", f"{limit} sn üstü boşluk yok"))
    out.append((INFO, "ses notu", "Müzik karışımında boşluk ölçümü zayıf kalır; kesin sonuç için yalnızca konuşma kanalında çalıştır."))


def scene_times(path, spec):
    thr = spec["pacing"]["scene_threshold"]
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-an", "-vf",
             f"select=gt(scene\\,{thr}),showinfo", "-f", "null", "-"])
    return sorted(float(t) for t in re.findall(r"pts_time:([0-9.]+)", r.stderr))


def check_pacing(path, spec, dur, out):
    cuts = scene_times(path, spec)
    points = [0.0] + cuts + [dur]
    gaps = [(points[i], points[i + 1]) for i in range(len(points) - 1)]
    limit = spec["pacing"]["max_gap_between_visual_changes_s"]
    long_ = [g for g in gaps if g[1] - g[0] > limit]
    rate_ = len(cuts) / dur * 10 if dur else 0
    if long_:
        shown = ", ".join(f"{stamp(a)}-{stamp(b)}" for a, b in long_[:5])
        out.append((WARN, "görsel ritim", f"{len(long_)} aralıkta {limit} sn boyunca görsel değişim yok: {shown}."))
    else:
        out.append((PASS, "görsel ritim", f"{len(cuts)} değişim, her {limit} sn içinde (10 sn'de {rate_:.1f})"))
    out.append((INFO, "ritim notu", "Sahne algılama kesme ve belirgin görsel değişimi sayar; küçük animasyon ve zoomları kaçırabilir."))


def grab(path, t, dest):
    run(["ffmpeg", "-hide_banner", "-y", "-ss", f"{max(t, 0):.3f}", "-i", str(path),
         "-frames:v", "1", str(dest)])
    return dest.exists()


def ssim(a, b):
    r = run(["ffmpeg", "-hide_banner", "-i", str(a), "-i", str(b),
             "-lavfi", "[0:v][1:v]scale2ref[x][y];[x][y]ssim", "-f", "null", "-"])
    m = re.search(r"All:([0-9.]+)", r.stderr)
    return float(m.group(1)) if m else None


def check_hook_and_loop(path, spec, dur, out):
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        first, hook_end, last = tmp / "a.png", tmp / "b.png", tmp / "c.png"
        ok = grab(path, 0.05, first) and grab(path, min(spec["hook"]["window_s"], dur - 0.1), hook_end) \
            and grab(path, max(dur - 0.15, 0), last)
        if not ok:
            out.append((WARN, "kare analizi", "Kareler çıkarılamadı."))
            return
        s_hook, s_loop = ssim(first, hook_end), ssim(first, last)
    need = spec["hook"]["min_motion_ssim_drop"]
    if s_hook is not None:
        if 1 - s_hook < need:
            out.append((WARN, "açılış hareketi", f"İlk {spec['hook']['window_s']} sn'de görüntü neredeyse değişmiyor (SSIM {s_hook:.3f}). İlk kareye hareket, metin veya kesme ekle."))
        else:
            out.append((PASS, "açılış hareketi", f"İlk {spec['hook']['window_s']} sn'de görsel değişim var (SSIM {s_hook:.3f})"))
    if s_loop is not None:
        if s_loop >= 0.6:
            out.append((PASS, "döngü uyumu", f"Son kare ilk kareye benziyor (SSIM {s_loop:.2f})"))
        else:
            out.append((INFO, "döngü uyumu", f"Son kare ilk kareye benzemiyor (SSIM {s_loop:.2f}). Döngü için son sahneyi başa bağla; ses/cümle döngüsü de olabilir."))


def check_metadata(args, spec, out):
    m = spec["metadata"]
    if args.title is not None:
        n = len(args.title)
        out.append((PASS if n <= m["title_max_chars"] else WARN, "başlık",
                    f"{n} karakter (sınır {m['title_max_chars']})"))
    text = " ".join(x for x in (args.title, args.description) if x)
    if args.title is not None or args.description is not None:
        tags = re.findall(r"#\w+", text, re.U)
        uniq = list(dict.fromkeys(t.lower() for t in tags))
        lo, hi = m["hashtags_recommended"]
        if len(uniq) > m["hashtags_warn_above"]:
            out.append((WARN, "hashtag", f"{len(uniq)} hashtag: spam görünümü riski. {lo}-{hi} yeterli."))
        elif len(uniq) < lo:
            out.append((INFO, "hashtag", f"{len(uniq)} hashtag; öneri {lo}-{hi}."))
        elif len(uniq) > hi:
            out.append((INFO, "hashtag", f"{len(uniq)} hashtag; öneri {lo}-{hi}."))
        else:
            out.append((PASS, "hashtag", f"{len(uniq)} hashtag"))


def overlay(path, spec, at, dest):
    m = spec["captions"]["safe_margin_px"]
    w, h = spec["video"]["width"], spec["video"]["height"]
    boxes = [
        f"drawbox=x=0:y=0:w=iw:h={m['top']}:color=red@0.35:t=fill",
        f"drawbox=x=0:y=ih-{m['bottom']}:w=iw:h={m['bottom']}:color=red@0.35:t=fill",
        f"drawbox=x=0:y={m['top']}:w={m['left']}:h=ih-{m['top']}-{m['bottom']}:color=red@0.35:t=fill",
        f"drawbox=x=iw-{m['right']}:y={m['top']}:w={m['right']}:h=ih-{m['top']}-{m['bottom']}:color=red@0.35:t=fill",
    ]
    vf = f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2," + ",".join(boxes)
    r = run(["ffmpeg", "-hide_banner", "-y", "-ss", f"{at:.3f}", "-i", str(path),
             "-frames:v", "1", "-vf", vf, str(dest)])
    return r.returncode == 0


def main():
    p = argparse.ArgumentParser(description="YouTube Shorts teknik ön kontrolü")
    p.add_argument("video")
    p.add_argument("--spec", default=str(DEFAULT_SPEC), help="shorts_spec.yaml yolu")
    p.add_argument("--title")
    p.add_argument("--description")
    p.add_argument("--overlay", metavar="PNG", help="güvenli alan dışını kırmızıyla işaretleyen kare kaydet")
    p.add_argument("--at", type=float, default=2.0, help="overlay için saniye (varsayılan 2.0)")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    need_tools()
    path = Path(args.video)
    if not path.is_file():
        sys.exit(f"Dosya yok: {path}")
    spec = yaml.safe_load(Path(args.spec).read_text(encoding="utf-8"))

    out = []
    info = probe(path)
    v, dur = check_video(info, spec, out)
    if v and dur:
        check_audio(path, info, spec, out)
        check_silence(path, info, spec, dur, out)
        check_pacing(path, spec, dur, out)
        check_hook_and_loop(path, spec, dur, out)
    check_metadata(args, spec, out)
    if args.overlay:
        ok = overlay(path, spec, args.at, args.overlay)
        out.append((INFO, "güvenli alan", f"Şablon kaydedildi: {args.overlay}" if ok else "Şablon oluşturulamadı."))

    if args.json:
        print(json.dumps([{"level": l, "check": c, "message": m} for l, c, m in out],
                         ensure_ascii=False, indent=2))
    else:
        print(f"Dosya: {path.name}\n")
        for level, check, msg in out:
            print(f"[{level}] {check}: {msg}")
        n = {k: sum(1 for o in out if o[0] == k) for k in (FAIL, WARN)}
        print(f"\nSonuç: {n[FAIL]} hata, {n[WARN]} uyarı. "
              "Bu araç yalnızca teknik eksikleri ölçer; algoritma sonucunu garanti etmez.")
    sys.exit(1 if any(o[0] == FAIL for o in out) else 0)


if __name__ == "__main__":
    main()
