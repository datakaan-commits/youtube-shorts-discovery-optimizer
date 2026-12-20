# Shorts Keşfet Optimizasyonu

YouTube Shorts videolarının Shorts akışında daha geniş kitleye gösterilme ihtimalini artırmak için hazırlanmış bir yapay zekâ skill'i ve bir teknik kontrol aracı. Futbol ve spor kanalları için yazıldı, başka konulara da uyarlanabilir.

Keşfete girmeyi garanti etmez. YouTube sıralama ağırlıklarını yayımlamıyor. Skill, algoritmanın ölçtüğü davranışları (görüldü/kaydırıldı oranı, izlenen yüzde, tekrar izleme, paylaşım) her videoda sistematik biçimde iyileştirmeye odaklanır. Teknik araç ise ölçülebilen eksikleri (çözünürlük, ses seviyesi, ölü boşluk, görsel ritim) bulur.

## Dosyalar

| Dosya | Görevi |
|---|---|
| `SKILL.md` | Yapay zekâya verilen talimat: hook, senaryo, başlık, kontrol listesi, analitik teşhis |
| `shorts_spec.yaml` | Teknik şartname (çözünürlük, LUFS, güvenli alan, ritim, hashtag). Tüm değerler buradan değiştirilir |
| `check_short.py` | Dışa aktarılan videoyu şartnameye göre denetleyen betik |

## Skill modları

| Mod | Girdi | Çıktı |
|---|---|---|
| Yeni Short paketi | Konu, dil, süre | 3 hook seçeneği, zaman damgalı senaryo, loop kapanışı, kapanış mekanizması, kurgu notları, başlık, açıklama, sabitlenmiş yorum |
| Yayın öncesi kontrol | Senaryo veya kurgu açıklaması | 14 maddelik, 28 puanlık değerlendirme ve en fazla 3 düzeltme |
| Analitik teşhis | Studio metrikleri | Sorunun hook'ta mı, orta kısımda mı, loop'ta mı olduğu ve tek değişkenli sonraki deneme |
| Haftalık plan | Haftalık video sayısı, konu havuzu | Dengeli konu planı, seri formatı ve çeşitlilik matrisi |
| Teknik kontrol | `check_short.py` çıktısı | Her uyarı için neden ve düzeltme yolu |

## Skill kurulumu

SKILL.md dosyasının içeriği düz Markdown talimatıdır, her yapay zekâ aracında kullanılabilir.

- Claude: SKILL.md dosyasını skill olarak ekle.
- ChatGPT: Özel bir GPT oluştur. SKILL.md içindeki `---` satırları arasındaki başlık bloğunu çıkar, geri kalan metni "Instructions" alanına yapıştır.
- Gemini: Bir Gem oluştur ve aynı metni talimat alanına yapıştır.

## Teknik kontrol aracı

Gereksinimler: Python 3.8 veya üstü, ffmpeg (ffprobe dahil), PyYAML.

```
pip install pyyaml
python3 check_short.py video.mp4
python3 check_short.py video.mp4 --title "Başlık" --description "Açıklama #futbol #rekor"
python3 check_short.py video.mp4 --overlay guvenli_alan.png --at 2.0
python3 check_short.py video.mp4 --json
```

Ölçtükleri:

| Kontrol | Ne bakar |
|---|---|
| Çözünürlük, kare hızı, süre | 1080x1920, sabit kare hızı, 3 dakika sınırı |
| Ses seviyesi | -14 LUFS hedefi, true peak sınırı |
| Açılış sesi ve ölü boşluk | Açılışta sessizlik, konuşma aralarında 0,6 sn üstü boşluk |
| Görsel ritim | Görsel değişimler arasındaki en uzun süre (varsayılan 3 sn) |
| Açılış hareketi | İlk 1,5 saniyede görüntünün değişip değişmediği |
| Döngü uyumu | Son karenin ilk kareye benzerliği |
| Başlık ve hashtag | Karakter sayısı ve hashtag adedi |
| Güvenli alan şablonu | Güvenli alan dışını kırmızıyla işaretleyen kare (`--overlay`) |

Çıkış kodu: hata varsa 1, yoksa 0.

Ölçmedikleri: hook'un gücü, hikâye, bilgi doğruluğu, altyazının güvenli alanda olup olmadığı (şablonla gözle kontrol edilir), müzik ve konuşma dengesi. Sahne algılama küçük animasyonları kaçırabilir ve müzikli karışımda konuşma boşlukları ölçülemez; sonuçlar yol göstericidir.

## Sınırlar

- YouTube güvenli alan ölçülerini ve sıralama eşiklerini resmi olarak yayımlamaz. `shorts_spec.yaml` içindeki güvenli alan marjları kaynaklarda bulunan değerlerin ihtiyatlı bir çalışma şablonudur. Yayından önce telefonda kontrol et.
- Maç görüntüsü ve yayıncı klipleri telif riski taşır. Skill bunların yerine kendi hazırlanan grafik ve animasyonları önerir.
- Kitlesel ve şablonla çoğaltılmış içerik önerilmez. Toplu üretimde hook türü, görsel şablon ve ritim değiştirilir.
- Bot izlenme, sahte etkileşim ve yanıltıcı başlık önerilmez.
- Metriklerde sabit eşik yoktur. Kıyas, kanalın kendi geçmiş videolarına göre yapılır.
