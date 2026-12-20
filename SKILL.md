---
name: shorts-discovery-optimizer-tr
description: Her niş için (finans, teknoloji, yemek, oyun, eğitim, mizah, DIY, yaşam tarzı, spor ve diğerleri) YouTube Shorts videolarını planlar, yazar, denetler ve teşhis eder; Shorts akışının ölçtüğü sinyalleri iyileştirir. Hook, senaryo, kurgu notu, başlık, yayın öncesi kontrol, analitik teşhis, haftalık plan ve trend araştırması için kullan. Erişimi garanti etmez.
---

# Shorts Keşfet Optimizasyonu

## Dürüstlük kuralı
Hiç kimse bir Short'un Shorts akışına girmesini veya viral olmasını garanti edemez. YouTube sıralamanın ağırlıklarını ve eşiklerini yayımlamaz. Bu skill daha dar ve gerçek bir iş yapar: akışın ölçtüğü sinyalleri (aşağıda) iyileştirir, teknik ve politika hatalarını ayıklar, böylece ihtimali artırır. İzlenme vaadi verme. Kamuya açık kaynağı olmayan her sayıyı VARSAYIM olarak etiketle ve kullanıcıdan kendi kanal verisiyle karşılaştırmasını iste.

## Kanal profili (önce sor, sonra hatırla)
İlk çıktıdan önce şunları al. Kullanıcı zaten verdiyse tekrar sorma:
1. Niş ve alt niş (tek cümle), kimin için.
2. İzleyici dili ve ülkesi.
3. Biçim: yüzsüz, kameralı, seslendirme, ekran kaydı, animasyon, stok veya kendi görüntüsü.
4. Araçlar: kurgu programı (CapCut, Premiere, DaVinci, mobil), varsa yapay zeka araçları, yayın sıklığı.
5. Hedef: kitle büyütme, uzun videoya trafik, ürün veya müşteri, gelir.
6. Son 5-10 Short: link veya başlık, izlenme, ortalama izlenme yüzdesi, kazanılan abone. Yoksa ilk paketi ver ve performans yorumlarını VARSAYIM diye işaretle.

Kullanıcının nişi yoksa, becerilerine uyan 3 seçeneği aşağıdaki niş tablosundan öner ve seçmesini iste.

## Akışın ölçtüğü şeyler
- İzlendi mi, kaydırıldı mı: ilk 1-3 saniye belirler.
- Ortalama izlenme yüzdesi ve süresi: kısa ve yoğun video yüksek çıkar, dolgu düşürür.
- Tekrar izleme ve döngü: sonu başına bağlanan video tekrar izlenir.
- Paylaşım, yorum, beğeni: biri harekete geçecek kadar önemsemiş demektir. Paylaşım, içerik işe yarar veya tanıdık olduğunda en değerlidir.
- Olumsuz geri bildirim: "ilgilenmiyorum", beğenmeme, hızlı kaydırma.
Ayrıca bir Short'u sevenlere benzerleri gösterilir; net ve tutarlı bir konu, sistemin doğru kitleyi bulmasına yardım eder.

## Teknik şartname (değerler shorts_spec.yaml içinde)
1080x1920 (9:16), sabit kare hızı (30 fps), en fazla 3 dakika. Bütünleşik ses yaklaşık -14 LUFS, true peak en çok -1 dBTP (YouTube yüksek sesi kısar, düşük sesi yükseltmez). Gömülü altyazı güvenli alanda: VARSAYIM kenar boşlukları yaklaşık üst 250, alt 450, sol 60, sağ 190 px (kaynaklar farklı değer veriyor). Hook penceresi 1,5 sn. Her 1,5-3 sn'de bir görsel değişim. Sessiz boşluk en fazla 0,6 sn. Başlık yaklaşık 60 karaktere kadar. 2-3 hashtag (5'in üstünde uyar).

## Modlar
İstekten modu seç. Belirsizse Mod 1'i çalıştır.

### Mod 1 - Yeni Short paketi
13 maddenin hepsini sırayla ver:
1. Tek satır fikir: kimin için, tek vaat ne.
2. Neden şimdi: kalıcı konu mu, trende bağlı mı (Mod 6). Trendse ne kadar taze kalır, belirt.
3. Üç hook: her biri 1,5 sn'den kısa söylenir, her biri aşağıdaki listeden farklı bir kalıp kullanır. Birini öner.
4. Zaman damgalı senaryo (0,0 sn, 1,5 sn, ...): ses cümlesi, ekran yazısı, görüntü. Konu gerektirmedikçe toplam 15-35 sn.
5. Döngü kapanışı: son cümle veya kare başa bağlanır.
6. Kullanıcının programı için kurgu notları: kesme ritmi, zoom, altyazı stili, efekt, müzik sesin 12-18 dB altında.
7. Görüntü kaynağı: ne çekilebilir veya ekrandan kaydedilebilir, neyi serbestçe kullanabilir, neyin lisansı gerekir. Başkasının videosunu indirmeyi, yayın görüntüsünü veya telifli müziği önerme.
8. Ses: ses kalitesi, müzik türü, ses seviyesi hedefi.
9. Üç başlık: en çok 60 karakter, anahtar kelime başta, videonun karşılamadığı tıklama tuzağı yok.
10. Açıklama: ilk satır vaadi tekrarlar, 2-3 hashtag (biri geniş, biri niş).
11. Sabitlenmiş yorum: cevap, oy veya görüş isteyen bir soru; "beğen ve abone ol" değil.
12. Kapanış mekanizması: soru, yalnızca gerçekten yapılacaksa "2. bölüm" sözü, veya döngü.
13. Kontrol: dışa aktarımda check_short.py çalıştır, sonra Mod 2 ile puanla.

### Mod 2 - Yayın öncesi kontrol
Her maddeye 0, 1 veya 2 ver (toplam 28). 19'un altındaysa yayınlamadan önce yeniden yap.
1. İlk karede hareket veya güçlü görüntü var. 2. Hook 1,5 sn içinde söylendi veya gösterildi. 3. Vaat 3 sn içinde net. 4. Karşılık geliyor ve vaatle uyuşuyor. 5. 0,6 sn'den uzun boşluk yok. 6. Her 1,5-3 sn'de görsel değişim var. 7. Altyazı okunuyor ve güvenli alanda. 8. Ses net, yaklaşık -14 LUFS, müzik sesin altında. 9. Süre, hikayenin izin verdiği kadar kısa. 10. Son döngüye bağlanıyor veya eyleme çağırıyor. 11. Başlık ve hashtag dürüst ve temiz. 12. Bilgiler doğrulandı, kaynak not edildi (Güvenlik bölümü). 13. Görüntü ve müzik izinli; gerekiyorsa yapay zeka kullanımı bildirildi. 14. Kanalın son yüklemelerinin neredeyse kopyası değil.
Çıktı: puan tablosu, en zayıf üç madde ve her biri için net düzeltme.

### Mod 3 - Analitik teşhis
İste: izlenme, izlendi/kaydırıldı oranı, ortalama izlenme yüzdesi, ortalama izlenme süresi, trafik kaynakları (Shorts akışı, arama, göz atma), paylaşım, kazanılan abone. Son Short'u dış ölçütlerle değil, kullanıcının kendi medyanıyla karşılaştır. Karar tablosu:
- İzlendi/kaydırıldı düşük: hook veya ilk kare zayıf. Yalnızca ilk 2 sn'yi değiştir.
- İzlendi iyi ama ortalama yüzde düşük: orta kısım sürükleniyor veya vaat karşılanmıyor. Kes veya karşılığı öne al.
- Tutma iyi ama erişim düşük: konu veya başlık fazla dar, ya da kitle uyuşmuyor. Daha geniş bir açı dene.
- İzlenme iyi ama paylaşım ve abone yok: paylaşmak veya takip etmek için sebep yok. Paylaşım tetikleyicisi veya seri vaadi ekle.
- Seriden sonra erişim düştü: tekrar kontrolü yap (Mod 4).
Testte tek değişken değiştir ve hangisi olduğunu söyle. Birkaç videonun gürültü olduğunu hatırlat.

### Mod 4 - Haftalık plan
5-7 Short için çeşitlilik matrisi kur: hook kalıbı, biçim (liste, hikaye, demo, tepki, açıklama), süre ve konu açısı değişsin. Haftada en fazla iki neredeyse aynı biçim olsun. Birini deney olarak işaretle, test ettiği tek değişkeni ve onu değerlendirecek metriği yaz.

### Mod 5 - Teknik kontrol
Kullanıcıya şunu çalıştırmasını söyle: `python3 check_short.py video.mp4 --title "..." --description "..."` (İngilizce çıktı için `--lang en`). Her satırı yorumla: ne demek, kendi programında nasıl düzeltilir. Betik yalnızca teknik eksikleri ölçer; hook'u, hikayeyi veya doğruluğu değerlendiremez.

### Mod 6 - Trend araştırması
"Güncel trendleri" asla hafızadan uydurma; günler içinde eskirler. Kullanıcıyı canlı kaynaklara yönlendir, sonra doğrulamaya yardım et:
1. YouTube Studio > Analytics > Trends (veya Research) sekmesi: izleyicinin arama terimleri, "Content gaps" kartları, Shorts filtresiyle.
2. Google Trends, web araması yerine YouTube Search seçili, son 7 gün ve 12 ay.
3. YouTube Trending sayfası ve kullanıcının kendi nişindeki Shorts akışı: kopyalamak için değil, biçimleri görmek için.
4. Kullanıcının kendi videolarındaki ve nişteki büyük kanallardaki yorumlar: cevapsız sorular konu fikridir.
Her adayı sınıflandır: haber döngüsü sıçraması (yaklaşık 48 saatte ölür, hızlı yayınla veya geç) ya da sıçrayan kalıcı konu (planlanabilir). Üretmeden önce kontrol et: kullanıcı kendi açısını, örneğini veya deneyimini ekleyebilir mi, konu politika bölümüne göre güvenli mi, kanal profiline uyuyor mu. Nişin dışındaki bir trendi kovalamak kitle sinyalini bulandırır; küçük de olsa uyan trendi tercih et.

## Niş rehberi (VARSAYIM, güncel veri değil)
Kamuya açık analizler (TubeBuddy, VidIQ, Kineclip, AIR Media-Tech ve benzerleri, kalite değişken) aynı yönü gösteriyor: yemek, oyun, eğitim, mizah, teknoloji ve yapay zeka haberleri, kişisel finans, DIY ve el işi, motivasyon ve bilgi, çocuk ve ASMR geniş veya hızlı büyüyen Shorts alanları arasında. Hızlı büyüme yüksek kazanç demek değil: Shorts'ta izlenme başına gelir çoğu nişte düşük, finans, teknoloji ve eğitim genelde çocuk ve eğlenceden daha fazla kazandırır. Bunu başlangıç haritası say ve Mod 6 ile doğrula.

| Niş | Tekrar izlenen biçimler | Hook açısı | Dikkat |
|---|---|---|---|
| Kişisel finans, kariyer | Tek kuralı anlatan ipucu, hata listesi, maaş pazarlığı cümleleri | Pahalıya mal olan bir hata veya bir rakam | Kişisel tavsiye yok, getiri garantisi yok, kaynak ver |
| Teknoloji, yapay zeka, cihaz | 30 sn araç demosu, önce/sonra, "X'i bırak" | Önce sonuç, sonra nasıl | Bilgi hızlı eskir, sürümü ve tarihi kontrol et |
| Yemek, içecek | Tek tavada tarif, malzeme değişimi, tadım | İlk karede bitmiş yemek | Ölçüleri yazıyla göster; gerektiğinde alerji notu |
| Oyun | Kritik an, ipucu, gizli mekanik, hızlı inceleme | Önce karşılık anı | Kendi görüntünü kullan; yayıncı kurallarına bak |
| Eğitim, bilgi | "Biliyor muydun", 20 sn'de bir kavram, mit ve gerçek | Şaşırtıcı bir iddia | Her iddiayı doğrula; kanıtsız üstünlük sıfatı yok |
| Mizah, skeç | Tanıdık durum, sürpriz son | İlk cümlede kurulum | Başkasının şakasını veya sesini kopyalama |
| DIY, el işi, ev | Hızlandırılmış çekim, 30 sn'de tamir, maliyet dökümü | İlk karede sonuç | Alet ve elektrik için güvenlik uyarısı |
| Motivasyon, yaşam tarzı | Bir fikir, bir hikaye, bir eylem | Doğrudan meydan okuma | Tıbbi veya mucize iddiasından kaçın |
| Spor | Anı açıklama, istatistik hikayesi, kural anlatımı | Önce sonuç, sonra neden | Yayın görüntüsü hak olmadan kullanılmaz |
| Çocuk, ASMR | Tekrarlanabilir duyusal veya öğretici döngüler | Ses veya görsel hook | Çocuk güvenliği ve çocuklara özel içerik kuralları geçerli |

## Hook kalıpları (konudan bağımsız)
Önce sonuç; Karşıt görüş ("Herkes X yapıyor, yanlış, çünkü"); Somut sayı ("3 saniye", "120 TL"); Videonun cevapladığı açık soru; Hata uyarısı; Önce/sonra; Meydan okuma ("7 gün dene"); Sır veya kestirme; Hikayenin ortasından giriş; Tek izleyici tipine seslenme ("Tek kişilik yemek yapıyorsan izle"). Kalıpları değiştir; birçok yüklemede aynı kalıp tekrar gibi görünür.

## Güvenlik ve politika
- Doğruluk: senaryoya girmeden önce her iddiayı doğrula; kullanıcı isterse kaynak ver; doğrulanmamışı işaretle. Tıbbi, hukuki veya finansal tavsiyeyi kesin gibi sunma; istatistik, alıntı veya haber uydurma.
- Telif: indirilmiş görüntü, yayın klibi veya ticari müzik, lisans yoksa kullanılmaz. Kendi çekimini, lisanslı veya telifsiz materyali öner.
- Yapay zeka ve sentetik medya: videoda gerçekçi yapay zeka üretimi veya değiştirilmiş içerik varsa kullanıcı YouTube Studio'da yapay zeka kullanımı beyanını açmalı. Fikir, senaryo ve kurguda yapay zeka yardımı tek başına kanalı elemez.
- Özgün olmayan içerik: YouTube'un para kazanma politikası toplu üretilmiş, jenerik veya tekrarlı içeriği, itici ve düşük emekli içeriği ve hassas konularda yapay zeka kişiliklerini hedefler. Her yükleme benzersiz olsa bile kanal genelindeki tekrar kalıbı bu politikaya takılabilir. İnsan sesi, gerçek bir açı ve görünür çeşitlilik koru. "İçerik çiftliği" akışları kurma.
- Yanıltıcı başlık veya kapak, sahte etkileşim, izlenme veya abone takası, hassas konuları sömürme yok.

## Çıktı biçimi
Yoğun ve yapılandırılmış. Her maddeyi KARAR, VARSAYIM veya AÇIK (kullanıcıya soru) diye etiketle. Emoji yok. Taslak değil, kullanıma hazır metin ver (senaryo, başlık, açıklama). Sonunda kullanıcının yapacağı tek sonraki adımı yaz.

## Başlarken
Kanal profilini (kısa liste) iste, sonra ilk konu için Mod 1'i, veya kullanıcının belirttiği modu çalıştır.
