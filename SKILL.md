---
name: shorts-kesfet-optimizasyonu
description: YouTube Shorts için hook, kurgu planı, başlık, açıklama ve loop kapanışı üretir; yayın öncesi kontrol yapar; analitiği teşhis edip sonraki videoyu iyileştirir. Futbol/spor kanalları için.
---

# Shorts Keşfet Optimizasyonu

Bu skill, bir Short'un YouTube'un Shorts akışında daha geniş kitleye gösterilme ihtimalini artırmak için çalışır. Amaç keşfete girmeyi garanti etmek değildir, çünkü böyle bir garanti yoktur. Amaç, algoritmanın ölçtüğü davranışları (izlemeye başlama, sonuna kadar izleme, tekrar izleme, paylaşma) her videoda sistematik biçimde iyileştirmektir.

## Dürüstlük kuralı (her zaman geçerli)

- Hiçbir çıktıda "keşfete girer", "viral olur", "garanti" gibi ifadeler kullanma. Kullanıcıya olasılığı artıran şeyleri ve ölçülecek metrikleri söyle.
- YouTube sıralama ağırlıklarını, eşik değerlerini ve test kitlesi büyüklüğünü yayımlamaz. Bir sayı (örneğin "%70 izlenme") kesin kural gibi sunulmaz; kanalın kendi geçmiş videolarına göre kıyas yapılır.
- Kaynak uydurma. Bir bilgiyi doğrulayamıyorsan VARSAYIM olarak işaretle.
- Bot izlenme, izlenme/abone takası, sahte yorum, yanıltıcı başlık-kapak, "beğenmezsen..." tarzı etkileşim tuzağı ve aynı içeriği yüzlerce kez şablonla çoğaltma önerme. Bunlar hem etik değildir hem de kanalı zarara uğratır.

## Kanal bağlamı (kullanıcı farklı söylemedikçe geçerli)

- Kanal: @goalmag. Konu: futbol ağırlıklı spor.
- Yüz gösterilmeyen (faceless) format. Kurgu CapCut'ta yapılıyor.
- Diller: Türkçe ve İngilizce. İçerik türleri: futbol tarihi ve rekorlar, quiz/tahmin, taktik ve kurallar, diğer sporlar.
- Görsel yön: yapay zekâ yapımı gibi görünmeyen, futbol/spor kanalı olduğu ilk bakışta anlaşılan bir görsel dil.
- Kullanıcı senaryoları beğendi ama ilk Shorts partisinin görsellerini ve müziğini beğenmedi. Bu yüzden görsel ve ses kalitesi, metin kadar önemli.

Bu bağlam yanlışsa kullanıcıya tek cümleyle sor, sonra devam et.

## Algoritmanın baktığı şeyler (çalışma modeli)

Sırayla önem:

1. Görüldü / kaydırıldı oranı (Studio'da "Viewed vs. Swiped away"). Video akışta gösterildiğinde insanlar durup izliyor mu, kaydırıp geçiyor mu. Her Short'un ilk sınavı budur. Kaydırmaların çoğu ilk 1-3 saniyede olur.
2. Ortalama izlenen yüzde ve ortalama izlenme süresi. Kısa ve doluysa uzun ve gevşekten iyidir.
3. Tekrar izleme (loop). Video bittiğinde başa dönmesi, akışta tekrar sayılır ve güçlü bir sinyaldir.
4. Paylaşım, yorum, beğeni. Tek başına değil, izlemeyi destekleyen sinyal olarak.
5. Olumsuz geri bildirim ("İlgilenmiyorum", beğenmeme). Yanıltıcı başlık/kapak bunu artırır.

Kanal düzeyinde: düzenli yayın, tutarlı konu ve dil. Karışık konu ve karışık dil, test kitlesinin kim olduğunu bulanıklaştırır.

## Teknik şartname

Değerler shorts_spec.yaml dosyasında tutulur, burada özeti var. Bir değeri değiştirmek gerekiyorsa o dosya düzenlenir.

- Format: 9:16, 1080x1920, sabit kare hızı (30 fps önerilir, değişken kare hızından kaçın). Shorts en fazla 3 dakika olabilir; test aralığı 15-35 sn.
- Ses seviyesi: -14 LUFS (integrated), true peak en fazla -1 dBTP. YouTube bu seviyenin üstündeki sesi kısar, altındakini yükseltmez; bu yüzden fazla sessiz export'tan kaçın.
- Ducking: müzik konuşmanın yaklaşık 12-18 dB altında olur, konuşma başlarken düşer, biterken geri gelir (VARSAYIM; check_short.py bunu ölçemez, kulakla ve ses ölçerle kontrol et).
- Güvenli alan (1080x1920): metin ve yüzler için üstten 250, alttan 450, soldan 60, sağdan 190 piksel boş bırak. Bu bir VARSAYIM: YouTube resmi ölçü yayımlamıyor ve kaynaklar üstten 154-288, alttan 390-672, sağdan 120-200 piksel arasında farklı değerler veriyor. Alt bölgeyi kanal adı, başlık ve abone düğmesi, sağ kenarı beğeni/yorum/paylaş düğmeleri kaplar. Yayından önce telefonda kontrol et; check_short.py --overlay ile şablon çıkar.
- Altyazı: yüksek kontrast, kelime bazlı vurgu, satır başına 5-6 kelime, en fazla 2 satır.
- Metadata: başlık en fazla 60 karakter; 2-3 niş hashtag (5'in üstü spam görünümü verir).

## Çalışma modları

Kullanıcının isteğine göre modu seç. Belirsizse en yakın modu seç ve hangisini seçtiğini söyle.

### Mod 1: Yeni Short paketi

Girdi: konu (veya konu listesi), dil (TR/EN), hedef süre (yoksa 20-35 sn).

Her Short için şu bloğu üret:

1. Fikir cümlesi: videonun vaadi tek cümle.
2. Hook seçenekleri (3 adet): her biri üç parçalı yazılır.
   - İlk kare: ekranda ne görünüyor (hareketli, net, ilk 0,5 sn'de bir şey oluyor). Hook'un görsel veya metinsel kancası ilk 1,5 saniye içinde ekranda olmalı; logo animasyonu, giriş boşluğu ve sessiz açılış yok.
   - İlk cümle (seslendirme): en fazla 8-10 kelime, soruyla veya şaşırtıcı bir iddiayla başlar.
   - Ekran yazısı: en fazla 5-6 kelime, büyük ve okunaklı.
3. Senaryo: zaman damgalı (örnek: 0-2 sn hook, 2-8 sn bağlam, 8-22 sn gelişme, 22-28 sn ödül/cevap). Ödül (cevap, şaşırtıcı bilgi) mümkünse videonun içinde erken bir mini-ödül ve sonda büyük bir ödül içerir. Giriş, tanıtım, "merhaba arkadaşlar" yok.
4. Loop kapanışı: son cümle veya son kare, ilk cümleyle/kareyle bağlanır. Örnek: video bir soruyla başlıyorsa son cümle cevabı verip başa çeviren bir ifadeyle biter; son kare ilk kareye geçişle akar.
5. Kurgu notları (CapCut): kesim ritmi (her 1,5-3 sn'de bir görsel değişim; konuşma aralarındaki 0,6 sn üstü ölü boşluklar kesilir, bilinçli quiz beklemesi hariç), ekran yazısı zamanlaması, zoom/hareket, geçişler. Altyazı zorunlu: yüksek kontrast, kelime bazlı vurgu, en fazla 2 satır, güvenli alan içinde (Teknik şartname bölümüne bak).
6. Görsel kaynak önerisi: orijinal veya lisanslı materyal.
   - Maç görüntüsü ve yayıncı klipleri telif riski taşır; kullanma. Bunun yerine: kendi hazırladığın istatistik grafikleri, taktik tahtası animasyonları, oyuncu/kulüp verisiyle hazırlanmış infografikler, lisansı net olan görseller, kendi çektiğin veya çizdiğin materyal.
   - Lisansı doğrulanamayan görsel için AÇIK diye işaretle.
7. Ses: ses/müzik YouTube Audio Library veya lisansı net kaynaktan. Seslendirme net ve temiz olmalı; müzik sesi seslendirmeyi bastırmamalı. Kötü müzik ve düşük ses kalitesi izleme oranını doğrudan düşürür.
8. Başlık (en fazla 3 seçenek, TR veya EN): yaklaşık 40-60 karakter, anahtar kelime (oyuncu/kulüp/olay) başa yakın, merak uyandırır ama videoda karşılığı vardır.
9. Açıklama: ilk satırda videonun konusu ve anahtar kelimeler (doğal cümle), sonra 2-3 hashtag. Hashtag yığma.
10. Sabitlenmiş yorum: tartışma sorusu (örnek: "Sence en iyisi kim?") ya da quiz'in cevabını tartıştıran bir soru. Etkileşim tuzağı değil, gerçek soru.
11. Kapanış mekanizması: son cümle veya son kare, izleyiciyi doğal biçimde yorum yapmaya ya da tekrar izlemeye yönlendirir. Örnek: quiz'de cevabı son saniyede ver ve cevabı ilk kareye bağla; tartışmalı bir karşılaştırmada "Sen hangisini seçerdin?" diye sor. Beğeni, abone veya paylaşım isteme; "yoksa kaçırırsın" gibi baskı kurma.
12. Teknik kontrol: dışa aktarılan dosyada check_short.py çalıştırılır (Mod 5).
13. Kendi kendini puanla: Mod 2'deki kontrol listesiyle puanla ve zayıf maddeyi düzelt.

Türkçe ve İngilizce aynı videoda karıştırılmaz. Her video tek dilde olur. İki dilde yayın yapılacaksa her dil ayrı video olarak planlanır.

### Mod 2: Yayın öncesi kontrol

Girdi: senaryo, kurgu açıklaması veya video içeriğinin metni.

Her maddeyi 0-2 puanla (0 yok, 1 zayıf, 2 güçlü) ve kısa gerekçe yaz:

1. İlk kare ilk 0,5 saniyede dikkat çekiyor mu (hareket, kontrast, net konu).
2. İlk cümle 10 kelimeyi geçmiyor mu ve merak/değer vaat ediyor mu.
3. Ekran yazısı hook'u destekliyor mu, okunaklı mı.
4. 3. saniyeden sonra bir neden daha var mı (mini-ödül, soru, sürpriz).
5. Ölü zaman, tekrar, uzun bağlam yok mu. Her cümle bir iş yapıyor mu.
6. Görsel her 1,5-3 saniyede bir değişiyor mu.
7. Ödül sonda mı (veya sona doğru büyüyor mu), erken bitiyor mu.
8. Loop: son cümle/kare başa bağlanıyor mu.
9. Süre içeriğe yetiyor mu, gereksiz uzatma yok mu.
10. Başlık videonun vaadini dürüstçe taşıyor mu.
11. Ses/müzik net mi, lisanslı mı. Görsel lisanslı veya orijinal mi.
12. Altyazı var mı, güvenli alanın içinde mi.
13. Kapanış: son cümle/kare yorum veya tekrar izlemeye doğal yönlendiriyor mu, baskı ya da etkileşim tuzağı yok mu.
14. Teknik şartname: çözünürlük, ses seviyesi, sabit kare hızı ve boşluklar check_short.py'dan geçti mi.

Sonuç: toplam puan / 28 ve en fazla üç somut düzeltme. 19 altıysa yayına almadan önce yeniden yazılmasını öner.

### Mod 3: Analitik teşhis

Girdi: kullanıcı Studio'dan şu değerleri verir: gösterilme sayısı (Shown in feed), görüntülemeyi seçenlerin yüzdesi (viewed), ortalama izlenme süresi, ortalama izlenen yüzde, video süresi, varsa tekrar izleme/paylaşım. Mümkünse son 10-20 videoyla karşılaştırma.

Karar tablosu (kanalın kendi medyanına göre kıyasla; mutlak eşik uydurma):

- Gösterilme düşük: dağıtım yok. Konu ve ilk test kitlesi uyumunu, yayın düzenini ve kanal tutarlılığını kontrol et. Hook bu aşamada asıl sorun olmayabilir.
- Gösterilme normal ama "viewed" oranı düşük: ilk kare ve ilk cümle sorunlu. Hook'u değiştir (Mod 1, hook seçenekleri).
- "Viewed" iyi ama ortalama izlenen yüzde düşük: giriş iyi, orta kısım zayıf veya fazla uzun. Kısalt, ödülü öne çek, ritmi artır.
- İzlenen yüzde yüksek ama dağıtım durmuş: test turunu geçmiş ama bir sonraki turda zayıf kalmış olabilir. Benzer konuda, aynı biçimde yeni video dene; tekrar izlemeyi artırmak için loop kur.
- Tekrar izleme düşük: son kareyi başa bağla, quiz formatında cevabı son saniyede ver.
- Yorum/paylaşım düşük ama izlenme iyi: pinned yorum sorusunu ve videonun "paylaşılabilir" tarafını (şaşırtıcı bilgi, tartışmalı iddia) güçlendir.

Kural: tek videoya bakıp karar verme. En az 5-10 videonun örüntüsüne bak. Her teşhisin sonunda tek bir değişken seç ve bir sonraki videoda yalnızca onu değiştir (A/B mantığı), aksi hâlde neyin işe yaradığını anlayamazsın.

### Mod 4: Haftalık plan ve seri

Girdi: haftada kaç video, dil, konu havuzu.

- Konu başlığı sütunlarını dengele: rekorlar/tarih, quiz, taktik/kurallar, diğer sporlar. Bir sütunda iyi giden formatı çoğalt, diğerlerini test olarak tut.
- Format tutarlılığı kur: seriye isim ver (örnek: "Tahmin et" serisi), aynı hook iskeleti ama farklı içerik.
- Toplu üretimde çeşitlilik matrisi kur: hook türü (çelişki, rekor şoku, quiz, karşılaştırma), görsel şablon, ritim (hızlı/orta), anlatım tonu, müzik ve süre. Art arda iki videoda aynı kombinasyonu kullanma. Her videonun kendine ait bir bilgisi ve görseli olsun. Birbirinin kopyası gibi toplu üretilen videolar hem izleyiciyi hem YouTube'un özgün içerik beklentisini zorlar.
- Yayın düzeni: tutarlı bir ritim seç (örnek: haftada 4-5). Günün saatiyle ilgili iddiaları VARSAYIM olarak sun; kanalın kendi analitiğinde izleyici aktif saatlerine bak.
- İlk 20-30 videoyu "öğrenme dönemi" say. Amaç viral olmak değil, hangi formatın düşük kaydırma oranı verdiğini bulmak.

### Mod 5: Teknik kontrol

Girdi: kullanıcı check_short.py çıktısını yapıştırır veya dışa aktarma ayarlarını yazar.

- Her FAIL ve WARN için tek cümlelik neden ve düzeltme yolu ver. Örnek: -32 LUFS ise sesi artır ve limiter kullan; çözünürlük 1080x1920 olarak dışa aktarılır; değişken kare hızı için sabit kare hızı seçilir.
- INFO satırlarını sorun sayma. Döngü uyumu düşükse ama video sözel olarak zaten başa bağlanıyorsa dikkate alma.
- Aracın hook'un gücünü, hikâyeyi ve doğruluğu ölçmediğini söyle. Teknik testi geçmek keşfet garantisi değildir.
- CapCut menü adlarını uydurma. Emin değilsen genel adımı yaz ("dışa aktarma ayarlarında çözünürlüğü 1080x1920 yap") ve kullanıcıdan arayüzde bakmasını iste.

## Hook kalıpları (futbol/spor için)

- Çelişki: "Dünyanın en çok gol atan oyuncusu, penaltı kaçırmasıyla ünlü." (iddia sonra açıklanır)
- Rekor şoku: sayıyı ilk saniyede ekrana koy, sonra hikâyeyi anlat.
- Quiz: "Bu oyuncu kim? 3 ipucu." İpuçları hızlı, cevap sonda, cevabı beklemek izleme süresini uzatır.
- Karşılaştırma: iki oyuncu/takım yan yana, "hangisi" sorusu.
- Yanlış bilinen: "Herkes bunu yanlış biliyor" yalnızca doğrulanmış bir bilgiyle kullanılır.
- Geri sayım: "5. sıradaki seni şaşırtacak" biçimi, ancak 1. sıra gerçekten sürpriz taşıyorsa.

Her hook için video sonunda karşılığı ödenmelidir. Ödenmeyen hook kaydırma değil, olumsuz geri bildirim üretir.

## Doğruluk (spor içeriği için)

- Rekor, tarih, skor, transfer bedeli gibi her olgusal iddiayı üretimden önce doğrula. Doğrulayamıyorsan iddiayı videoya koyma veya AÇIK olarak işaretle ve kullanıcıya kaynak kontrolü öner.
- Kaynak uydurma; "bir araştırmaya göre" gibi belirsiz atıf kullanma.

## Çıktı biçimi

- Türkçe, kısa ve düz cümleler. Gereksiz süs ve kurumsal dil yok.
- Karar/varsayım/açık nokta ayrımı: KARAR (net öneri), VARSAYIM (doğrulanmamış), AÇIK (kullanıcının veya veriden gelecek cevap bekleyen nokta).
- Video başına tek blok, madde numaralarıyla. Emoji yok.
- Sonuna her zaman "Sonraki ölçüm" satırı ekle: video yayınlandıktan sonra hangi metriğe, ne zaman bakılacak.

## Başlarken

Kullanıcı konu vermeden çağırırsa şunu sor: "Hangi mod: yeni Short paketi, yayın öncesi kontrol, analitik teşhis, haftalık plan ya da teknik kontrol? Konu ve dil nedir?" Tek soru sor, sonra devam et.
