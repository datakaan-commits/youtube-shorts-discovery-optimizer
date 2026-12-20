#!/usr/bin/env python3
"""YouTube Shorts technical pre-check / teknik ön kontrol (TR/EN).

Audits an exported video file against shorts_spec.yaml: resolution, frame rate, duration,
loudness (LUFS), speech gaps, visual-change rhythm, opening motion, loop fit and
(optionally) title/hashtags.
Dışa aktarılmış videoyu shorts_spec.yaml değerlerine göre denetler.

This tool does not guarantee any algorithm outcome; it only finds measurable technical gaps.
Hook strength, story and accuracy are not measured.
Bu araç algoritma sonucunu garanti etmez; yalnızca ölçülebilir teknik eksikleri bulur.

Requirements / Gereksinimler: ffmpeg, ffprobe, Python 3.8+, PyYAML (pip install pyyaml)

Usage / Kullanım:
    python3 check_short.py video.mp4 --lang en
    python3 check_short.py video.mp4 --title "Title" --description "Text #topic #tag"
    python3 check_short.py video.mp4 --overlay safe_zone.png --at 2.0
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
    sys.exit("PyYAML required / gerekli: pip install pyyaml")

DEFAULT_SPEC = Path(__file__).with_name("shorts_spec.yaml")
PASS, WARN, FAIL, INFO = "PASS", "WARN", "FAIL", "INFO"

# key: (label, message) per language
TEXT = {
    "tr": {
        "no_video": ("video", "Video akışı yok."),
        "res_ok": ("çözünürlük", "{w}x{h}"),
        "res_warn": ("çözünürlük", "{w}x{h}: oran 9:16 ama {ww}x{wh} değil. Daha düşük çözünürlük kaliteyi düşürür."),
        "res_fail": ("çözünürlük", "{w}x{h}: 9:16 dikey değil. {ww}x{wh} olarak dışa aktar."),
        "fps_vfr": ("kare hızı", "Değişken kare hızı (r={r:.2f}, ort={a:.2f}). Sabit kare hızıyla dışa aktar."),
        "fps_ok": ("kare hızı", "{r:.2f} fps, sabit"),
        "fps_bad": ("kare hızı", "{r:.2f} fps: beklenen değerler {allowed}"),
        "dur_fail": ("süre", "{d:.1f} sn: Shorts sınırını aşıyor."),
        "dur_ok": ("süre", "{d:.1f} sn (öneri aralığında)"),
        "dur_info": ("süre", "{d:.1f} sn: öneri aralığı {lo}-{hi} sn. Zorunlu değil; kanalın verisiyle karşılaştır."),
        "no_audio": ("ses", "Ses akışı yok."),
        "lufs_fail": ("ses seviyesi", "Ses seviyesi ölçülemedi."),
        "lufs_ok": ("ses seviyesi", "{v:.1f} LUFS (hedef {t})"),
        "lufs_low": ("ses seviyesi", "{v:.1f} LUFS: hedefin altında. YouTube sessiz videoyu yükseltmez; sesi artır."),
        "lufs_high": ("ses seviyesi", "{v:.1f} LUFS: hedefin üstünde. YouTube kısar ama dinamik kaybı ve bozulma riski var."),
        "tp_bad": ("true peak", "{v:.1f} dBTP: sınır {lim}. Limiter kullan."),
        "tp_ok": ("true peak", "{v:.1f} dBTP"),
        "lead_fail": ("açılış sesi", "İlk {v:.1f} sn sessiz. Hook açılışta duyulmalı."),
        "lead_ok": ("açılış sesi", "Açılışta sessizlik yok"),
        "gap_warn": ("ölü boşluk", "{n} boşluk {lim} sn'den uzun: {shown}. Kes veya doldur (bilinçli bekleme hariç)."),
        "gap_ok": ("ölü boşluk", "{lim} sn üstü boşluk yok"),
        "audio_note": ("ses notu", "Müzik karışımında boşluk ölçümü zayıf kalır; kesin sonuç için yalnızca konuşma kanalında çalıştır."),
        "pace_warn": ("görsel ritim", "{n} aralıkta {lim} sn boyunca görsel değişim yok: {shown}."),
        "pace_ok": ("görsel ritim", "{n} değişim, her {lim} sn içinde (10 sn'de {r:.1f})"),
        "pace_note": ("ritim notu", "Sahne algılama kesme ve belirgin görsel değişimi sayar; küçük animasyon ve zoomları kaçırabilir."),
        "frames_warn": ("kare analizi", "Kareler çıkarılamadı."),
        "hook_warn": ("açılış hareketi", "İlk {w} sn'de görüntü neredeyse değişmiyor (SSIM {s:.3f}). İlk kareye hareket, metin veya kesme ekle."),
        "hook_ok": ("açılış hareketi", "İlk {w} sn'de görsel değişim var (SSIM {s:.3f})"),
        "loop_ok": ("döngü uyumu", "Son kare ilk kareye benziyor (SSIM {s:.2f})"),
        "loop_info": ("döngü uyumu", "Son kare ilk kareye benzemiyor (SSIM {s:.2f}). Döngü için son sahneyi başa bağla; ses/cümle döngüsü de olabilir."),
        "title": ("başlık", "{n} karakter (sınır {lim})"),
        "tags_warn": ("hashtag", "{n} hashtag: spam görünümü riski. {lo}-{hi} yeterli."),
        "tags_info": ("hashtag", "{n} hashtag; öneri {lo}-{hi}."),
        "tags_ok": ("hashtag", "{n} hashtag"),
        "overlay_ok": ("güvenli alan", "Şablon kaydedildi: {p}"),
        "overlay_fail": ("güvenli alan", "Şablon oluşturulamadı."),
        "file": "Dosya",
        "result": "Sonuç: {f} hata, {w} uyarı. Bu araç yalnızca teknik eksikleri ölçer; algoritma sonucunu garanti etmez.",
        "missing_tools": "Eksik araç: {t}",
        "no_file": "Dosya yok: {p}",
        "ffprobe_fail": "ffprobe dosyayı okuyamadı: {e}",
        "sec": "sn",
    },
    "en": {
        "no_video": ("video", "No video stream."),
        "res_ok": ("resolution", "{w}x{h}"),
        "res_warn": ("resolution", "{w}x{h}: 9:16 ratio but not {ww}x{wh}. Lower resolution reduces quality."),
        "res_fail": ("resolution", "{w}x{h}: not 9:16 vertical. Export as {ww}x{wh}."),
        "fps_vfr": ("frame rate", "Variable frame rate (r={r:.2f}, avg={a:.2f}). Export with a constant frame rate."),
        "fps_ok": ("frame rate", "{r:.2f} fps, constant"),
        "fps_bad": ("frame rate", "{r:.2f} fps: expected values {allowed}"),
        "dur_fail": ("duration", "{d:.1f} s: exceeds the Shorts limit."),
        "dur_ok": ("duration", "{d:.1f} s (within the suggested range)"),
        "dur_info": ("duration", "{d:.1f} s: suggested range {lo}-{hi} s. Not required; compare with your channel data."),
        "no_audio": ("audio", "No audio stream."),
        "lufs_fail": ("loudness", "Loudness could not be measured."),
        "lufs_ok": ("loudness", "{v:.1f} LUFS (target {t})"),
        "lufs_low": ("loudness", "{v:.1f} LUFS: below target. YouTube does not raise quiet videos; increase the level."),
        "lufs_high": ("loudness", "{v:.1f} LUFS: above target. YouTube turns it down, with a risk of dynamic loss and distortion."),
        "tp_bad": ("true peak", "{v:.1f} dBTP: limit {lim}. Use a limiter."),
        "tp_ok": ("true peak", "{v:.1f} dBTP"),
        "lead_fail": ("opening audio", "The first {v:.1f} s are silent. The hook must be audible at the start."),
        "lead_ok": ("opening audio", "No silence at the start"),
        "gap_warn": ("dead air", "{n} gap(s) longer than {lim} s: {shown}. Cut or fill (deliberate pauses excepted)."),
        "gap_ok": ("dead air", "No gaps longer than {lim} s"),
        "audio_note": ("audio note", "Gap detection is weak on a music mix; for a reliable result run it on the voice track only."),
        "pace_warn": ("visual rhythm", "{n} span(s) with no visual change for over {lim} s: {shown}."),
        "pace_ok": ("visual rhythm", "{n} changes, one at least every {lim} s ({r:.1f} per 10 s)"),
        "pace_note": ("rhythm note", "Scene detection counts cuts and clear visual changes; it can miss small animations and zooms."),
        "frames_warn": ("frame analysis", "Frames could not be extracted."),
        "hook_warn": ("opening motion", "The picture barely changes in the first {w} s (SSIM {s:.3f}). Add motion, text or a cut to the first frames."),
        "hook_ok": ("opening motion", "Visual change in the first {w} s (SSIM {s:.3f})"),
        "loop_ok": ("loop fit", "The last frame resembles the first (SSIM {s:.2f})"),
        "loop_info": ("loop fit", "The last frame does not resemble the first (SSIM {s:.2f}). Connect the final scene to the start; a spoken or audio loop also works."),
        "title": ("title", "{n} characters (limit {lim})"),
        "tags_warn": ("hashtags", "{n} hashtags: looks spammy. {lo}-{hi} is enough."),
        "tags_info": ("hashtags", "{n} hashtags; suggested {lo}-{hi}."),
        "tags_ok": ("hashtags", "{n} hashtags"),
        "overlay_ok": ("safe zone", "Template saved: {p}"),
        "overlay_fail": ("safe zone", "Template could not be created."),
        "file": "File",
        "result": "Result: {f} error(s), {w} warning(s). This tool only measures technical gaps; it does not guarantee any algorithm outcome.",
        "missing_tools": "Missing tool: {t}",
        "no_file": "File not found: {p}",
        "ffprobe_fail": "ffprobe could not read the file: {e}",
        "sec": "s",
    },
}
LANG = "tr"


def add(out, level, key, **kw):
    label, msg = TEXT[LANG][key]
    out.append((level, label, msg.format(**kw)))


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def need_tools():
    missing = [t for t in ("ffmpeg", "ffprobe") if not shutil.which(t)]
    if missing:
        sys.exit(TEXT[LANG]["missing_tools"].format(t=", ".join(missing)))


def probe(path):
    r = run(["ffprobe", "-v", "error", "-print_format", "json",
             "-show_streams", "-show_format", str(path)])
    if r.returncode:
        sys.exit(TEXT[LANG]["ffprobe_fail"].format(e=r.stderr.strip()))
    return json.loads(r.stdout)


def rate(s):
    try:
        n, d = s.split("/")
        return float(n) / float(d) if float(d) else 0.0
    except (ValueError, AttributeError):
        return 0.0


def stamp(t):
    return f"{t:.1f} {TEXT[LANG]['sec']}"


def check_video(info, spec, out):
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if not v:
        add(out, FAIL, "no_video")
        return None, None
    w, h = int(v["width"]), int(v["height"])
    ww, wh = spec["video"]["width"], spec["video"]["height"]
    if (w, h) == (ww, wh):
        add(out, PASS, "res_ok", w=w, h=h)
    elif abs(w / h - ww / wh) < 0.01:
        add(out, WARN, "res_warn", w=w, h=h, ww=ww, wh=wh)
    else:
        add(out, FAIL, "res_fail", w=w, h=h, ww=ww, wh=wh)

    fps, avg = rate(v.get("r_frame_rate")), rate(v.get("avg_frame_rate"))
    if fps and avg and abs(fps - avg) / fps > 0.01:
        add(out, WARN, "fps_vfr", r=fps, a=avg)
    elif round(fps) in spec["video"]["allowed_fps"]:
        add(out, PASS, "fps_ok", r=fps)
    else:
        add(out, WARN, "fps_bad", r=fps, allowed=spec["video"]["allowed_fps"])

    dur = float(info["format"].get("duration") or v.get("duration") or 0)
    lo, hi = spec["video"]["recommended_duration_s"]
    if dur > spec["video"]["max_duration_s"]:
        add(out, FAIL, "dur_fail", d=dur)
    elif lo <= dur <= hi:
        add(out, PASS, "dur_ok", d=dur)
    else:
        add(out, INFO, "dur_info", d=dur, lo=lo, hi=hi)
    return v, dur


def check_audio(path, info, spec, out):
    if not any(s["codec_type"] == "audio" for s in info["streams"]):
        add(out, FAIL, "no_audio")
        return
    a = spec["audio"]
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af",
             f"loudnorm=I={a['target_lufs']}:TP={a['max_true_peak_dbtp']}:LRA=11:print_format=json",
             "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if not m:
        add(out, WARN, "lufs_fail")
        return
    d = json.loads(m.group(0))
    lufs, tp = float(d["input_i"]), float(d["input_tp"])
    diff = lufs - a["target_lufs"]
    if abs(diff) <= a["tolerance_lu"]:
        add(out, PASS, "lufs_ok", v=lufs, t=a["target_lufs"])
    elif diff < 0:
        add(out, WARN, "lufs_low", v=lufs)
    else:
        add(out, WARN, "lufs_high", v=lufs)
    if tp > a["max_true_peak_dbtp"]:
        add(out, WARN, "tp_bad", v=tp, lim=a["max_true_peak_dbtp"])
    else:
        add(out, PASS, "tp_ok", v=tp)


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
        add(out, FAIL, "lead_fail", v=lead[1])
    else:
        add(out, PASS, "lead_ok")
    limit = spec["silence"]["max_gap_s"]
    bad = [g for g in gaps if g[1] - g[0] > limit and g[0] > 0.05]
    if bad:
        shown = ", ".join(f"{stamp(a)}-{stamp(b)}" for a, b in bad[:5])
        add(out, WARN, "gap_warn", n=len(bad), lim=limit, shown=shown)
    else:
        add(out, PASS, "gap_ok", lim=limit)
    add(out, INFO, "audio_note")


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
    per10 = len(cuts) / dur * 10 if dur else 0
    if long_:
        shown = ", ".join(f"{stamp(a)}-{stamp(b)}" for a, b in long_[:5])
        add(out, WARN, "pace_warn", n=len(long_), lim=limit, shown=shown)
    else:
        add(out, PASS, "pace_ok", n=len(cuts), lim=limit, r=per10)
    add(out, INFO, "pace_note")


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
    window = spec["hook"]["window_s"]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        first, hook_end, last = tmp / "a.png", tmp / "b.png", tmp / "c.png"
        ok = grab(path, 0.05, first) and grab(path, min(window, dur - 0.1), hook_end) \
            and grab(path, max(dur - 0.15, 0), last)
        if not ok:
            add(out, WARN, "frames_warn")
            return
        s_hook, s_loop = ssim(first, hook_end), ssim(first, last)
    if s_hook is not None:
        if 1 - s_hook < spec["hook"]["min_motion_ssim_drop"]:
            add(out, WARN, "hook_warn", w=window, s=s_hook)
        else:
            add(out, PASS, "hook_ok", w=window, s=s_hook)
    if s_loop is not None:
        add(out, PASS if s_loop >= 0.6 else INFO, "loop_ok" if s_loop >= 0.6 else "loop_info", s=s_loop)


def check_metadata(args, spec, out):
    m = spec["metadata"]
    if args.title is not None:
        n = len(args.title)
        add(out, PASS if n <= m["title_max_chars"] else WARN, "title", n=n, lim=m["title_max_chars"])
    text = " ".join(x for x in (args.title, args.description) if x)
    if args.title is not None or args.description is not None:
        tags = re.findall(r"#\w+", text, re.U)
        uniq = list(dict.fromkeys(t.lower() for t in tags))
        lo, hi = m["hashtags_recommended"]
        n = len(uniq)
        if n > m["hashtags_warn_above"]:
            add(out, WARN, "tags_warn", n=n, lo=lo, hi=hi)
        elif n < lo or n > hi:
            add(out, INFO, "tags_info", n=n, lo=lo, hi=hi)
        else:
            add(out, PASS, "tags_ok", n=n)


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
    global LANG
    p = argparse.ArgumentParser(description="YouTube Shorts technical pre-check / teknik ön kontrol")
    p.add_argument("video")
    p.add_argument("--lang", choices=["tr", "en"], default="tr", help="output language / çıktı dili")
    p.add_argument("--spec", default=str(DEFAULT_SPEC), help="path to shorts_spec.yaml")
    p.add_argument("--title")
    p.add_argument("--description")
    p.add_argument("--overlay", metavar="PNG", help="save a frame with the unsafe area tinted red")
    p.add_argument("--at", type=float, default=2.0, help="second to use for --overlay (default 2.0)")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()
    LANG = args.lang

    need_tools()
    path = Path(args.video)
    if not path.is_file():
        sys.exit(TEXT[LANG]["no_file"].format(p=path))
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
        if overlay(path, spec, args.at, args.overlay):
            add(out, INFO, "overlay_ok", p=args.overlay)
        else:
            add(out, INFO, "overlay_fail")

    if args.json:
        print(json.dumps([{"level": l, "check": c, "message": m} for l, c, m in out],
                         ensure_ascii=False, indent=2))
    else:
        print(f"{TEXT[LANG]['file']}: {path.name}\n")
        for level, check, msg in out:
            print(f"[{level}] {check}: {msg}")
        n_fail = sum(1 for o in out if o[0] == FAIL)
        n_warn = sum(1 for o in out if o[0] == WARN)
        print("\n" + TEXT[LANG]["result"].format(f=n_fail, w=n_warn))
    sys.exit(1 if any(o[0] == FAIL for o in out) else 0)


if __name__ == "__main__":
    main()
