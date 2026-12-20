# Shorts Keşfet Optimizasyonu

Her niş için (finans, teknoloji, yemek, oyun, eğitim, mizah, DIY, yaşam tarzı, spor ve diğerleri) YouTube Shorts üretimini, Shorts akışının ölçtüğü sinyallere göre planlayan, denetleyen ve teşhis eden bir skill ve küçük bir teknik kontrol aracı. English: [README.en.md](README.en.md)

Önemli: Hiçbir araç Shorts akışına girmeyi veya viral olmayı garanti edemez. Bu proje ihtimali artırmak için hook, tutma, döngü, ses, altyazı ve politika hatalarını ele alır.

## Dosyalar

| Dosya | Ne işe yarar |
|---|---|
| SKILL.md | Tam yöntem, Türkçe (6 mod, niş rehberi, politika kuralları) |
| SKILL.en.md | Aynısı İngilizce |
| gpt-instructions.md | ChatGPT özel GPT ve Gemini Gem için kısa talimat, Türkçe (yaklaşık 5.400 karakter) |
| gpt-instructions.en.md | Aynısı İngilizce (yaklaşık 5.400 karakter) |
| shorts_spec.yaml | Teknik değerler (çözünürlük, LUFS, güvenli alan, hook penceresi) |
| check_short.py | Dışa aktarılan videoyu ölçen betik (`--lang tr` veya `--lang en`) |

## Modlar

| Mod | Amaç |
|---|---|
| 1 Yeni Short paketi | Fikir, 3 hook, senaryo, kurgu notu, başlık, açıklama, sabit yorum |
| 2 Yayın öncesi kontrol | 14 madde, 28 puan, 19 altında yeniden yap |
| 3 Analitik teşhis | Kendi medyanla karşılaştırıp tek değişkenli düzeltme |
| 4 Haftalık plan | Hook, biçim ve açı çeşitliliği olan 5-7 Short |
| 5 Teknik kontrol | check_short.py çıktısını yorumlama |
| 6 Trend araştırması | YouTube Studio Trends, Google Trends (YouTube Search), Trending; haber sıçraması ile kalıcı konuyu ayırma |

## Kurulum

Claude: SKILL.md dosyasını skill olarak ekle (veya içeriğini bir Projeye yükle).

ChatGPT (özel GPT):
1. Yeni GPT oluştur. Talimat alanına gpt-instructions.md içeriğini yapıştır. Alanın sınırı 8.000 karakterdir; tam SKILL.md buna sığmaz.
2. Knowledge bölümüne SKILL.md, shorts_spec.yaml ve check_short.py dosyalarını yükle.
3. İngilizce için gpt-instructions.en.md ve SKILL.en.md kullan.

Gemini (Gem):
1. Yeni Gem oluştur, gpt-instructions.md içeriğini talimat olarak yapıştır.
2. SKILL.md ve shorts_spec.yaml dosyalarını bilgi dosyası olarak ekle (Gem başına en çok 10 dosya).

## Kontrol aracı

Gereksinimler: ffmpeg, ffprobe, Python 3.8+, PyYAML (`pip install pyyaml`).

```
python3 check_short.py video.mp4
python3 check_short.py video.mp4 --lang en --title "Başlık" --description "Metin #konu #etiket"
python3 check_short.py video.mp4 --overlay guvenli_alan.png --at 2.0
python3 check_short.py video.mp4 --json
```

Ölçtükleri: çözünürlük ve oran, sabit kare hızı, süre, ses seviyesi (LUFS) ve true peak, açılışta sessizlik, ölü boşluk, görsel değişim ritmi, ilk 1,5 sn'de hareket, son karenin ilk kareye benzerliği, başlık uzunluğu, hashtag sayısı. Hata varsa çıkış kodu 1 olur.

Ölçmedikleri: hook'un gücü, hikaye, bilgi doğruluğu, telif, konunun trend olup olmadığı. Bunlar için skill'deki modlar var.

## Sınırlar

- Niş tablosundaki bilgiler ikincil kaynaklara dayanır ve VARSAYIM'dır; güncel trend listesi değildir. Trendi Mod 6'daki canlı kaynaklardan al.
- Güvenli alan kenar boşlukları kaynaklara göre değişir; shorts_spec.yaml içinde ayarlanabilir.
- Betik gerçek bir CapCut dışa aktarımıyla henüz denenmedi; sentetik örneklerle test edildi.
- Yapay zeka kullanımı beyanı ve özgün olmayan içerik politikası kullanıcının sorumluluğundadır; skill bunları hatırlatır, yerine geçmez.
