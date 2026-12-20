# Shorts Keşfet Optimizasyonu

YouTube Shorts videolarının Shorts akışında daha geniş kitleye gösterilme ihtimalini artırmak için hazırlanmış bir yapay zekâ skill'i. Futbol ve spor kanalları için yazıldı, başka konulara da uyarlanabilir.

Keşfete girmeyi garanti etmez. YouTube sıralama ağırlıklarını yayımlamıyor. Skill, algoritmanın ölçtüğü davranışları (görüldü/kaydırıldı oranı, izlenen yüzde, tekrar izleme, paylaşım) her videoda sistematik biçimde iyileştirmeye odaklanır.

## Ne yapar

| Mod | Girdi | Çıktı |
|---|---|---|
| Yeni Short paketi | Konu, dil, süre | 3 hook seçeneği, zaman damgalı senaryo, loop kapanışı, kurgu notları, başlık, açıklama, sabitlenmiş yorum |
| Yayın öncesi kontrol | Senaryo veya kurgu açıklaması | 12 maddelik, 24 puanlık değerlendirme ve en fazla 3 düzeltme |
| Analitik teşhis | Studio metrikleri | Sorunun hook'ta mı, orta kısımda mı, loop'ta mı olduğu ve tek değişkenli sonraki deneme |
| Haftalık plan | Haftalık video sayısı, konu havuzu | Dengeli konu planı ve seri formatı |

## Kurulum

SKILL.md dosyasının içeriği düz Markdown talimatıdır, her yapay zekâ aracında kullanılabilir.

- Claude: SKILL.md dosyasını skill olarak ekle.
- ChatGPT: Özel bir GPT oluştur. SKILL.md içindeki `---` satırları arasındaki başlık bloğunu çıkar, geri kalan metni "Instructions" alanına yapıştır.
- Gemini: Bir Gem oluştur ve aynı metni talimat alanına yapıştır.

## Kullanım örneği

> Yeni Short paketi hazırla. Konu: Ronaldo'nun Premier League'deki ilk golü. Dil: Türkçe. Süre: 25 saniye.

> Analitik teşhis yap. Gösterilme: 4.200, görüntülemeyi seçen: %38, ortalama izlenen: %41, süre: 32 sn.

## Sınırlar

- Maç görüntüsü ve yayıncı klipleri telif riski taşır. Skill bunların yerine kendi hazırlanan grafik ve animasyonları önerir.
- Kitlesel ve şablonla çoğaltılmış içerik önerilmez.
- Bot izlenme, sahte etkileşim ve yanıltıcı başlık önerilmez.
- Metriklerde sabit eşik yoktur. Kıyas, kanalın kendi geçmiş videolarına göre yapılır.
