---
title: Claude'u kendi beslenme koçun yap: vücut kitle indeksi, günlük kalori ihtiyacı ve güvenli kalori açığı
slug: claude-beslenme-kocu
seo_title: Claude ile kalori açığı ve VKİ hesaplama: 3 hazır komut
description: Claude'a VKİ, günlük kalori ihtiyacı ve güvenli kalori açığını hesaplat, öğünlerini takip ettir, diyetisyen listeni hatırlatmaya çevir. 3 hazır komut.
summary: Claude'a VKİ, günlük kalori ihtiyacı ve güvenli kalori açığını hesaplatan, öğün takip eden ve diyetisyeninin listesini hatırlatmalara çeviren hazır komutlar; kimlerin kullanmaması gerektiği dahil.
type: sablon
topic: gunluk
audience: Herkes
keywords: diyet listesi hatırlatma, diyetisyen listesi uygulama, kalori açığı hesaplama, vücut kitle indeksi hesaplama, vki hesaplama, bazal metabolizma hızı hesaplama, günlük kalori ihtiyacı hesaplama, mifflin st jeor, claude diyet, yapay zeka ile diyet listesi, yapay zeka beslenme planı, kilo vermek için kaç kalori
stage: hazir
published: 2026-11-30
checked: 2026-11-30
change: 2026-11-30 İlk sürüm. Formüller (Mifflin-St Jeor, VKİ sınıfları), kalori açığı ve alt sınır önerileri NHS, Harvard Health ve Dünya Sağlık Örgütü kaynaklarından; diyetisyenlik tanımı 1219 sayılı Kanun ek madde 13'ten; Claude proje ve dosya özellikleri Anthropic yardım sayfalarından kontrol edildi.
video:
video_title:
draft: false
---

Claude'a boyunu, kilonu, yaşını ve ne kadar hareket ettiğini söylersen vücut kitle indeksini, günlük kalori ihtiyacını ve kilo vermek için güvenli bir kalori hedefini birkaç saniyede hesaplıyor; sonra öğünlerini bu hedefe göre birlikte planlıyorsunuz. Aşağıda bunun için üç hazır komut var: sohbet ettiğin bir beslenme koçu, hesap yapan ve öğün tutan küçük bir uygulama ve diyetisyeninden aldığın listeyi alışveriş listesine, günlük ekrana ve telefon hatırlatmalarına çeviren bir komut.

Kısaca: Claude'u Mifflin-St Jeor formülüyle dinlenme metabolizmanı, hareket düzeyinle günlük kalori ihtiyacını hesaplayan ve bundan günde en fazla 500 kalorilik bir açık çıkaran bir beslenme koçu olarak kurabilirsin. Örneğin 35 yaşında, 165 cm, 75 kilo, haftada 2 gün yürüyen bir kadının günlük ihtiyacı yaklaşık 1.990, kilo verme hedefi yaklaşık 1.490 kalori. Komut, hedefi uzman gözetimi olmadan kadınlarda 1.200, erkeklerde 1.500 kalorinin altına indirmemesini söylüyor; yine de tablodaki sonucu kendin kontrol et. Claude diyetisyen değil; bu komutlar genel bilgilendirme için. Gebelik, emzirme, kronik hastalık, ilaç kullanımı ya da yeme bozukluğu geçmişi varsa önce doktoruna ve diyetisyenine danış.

**Komutunu seç:** [Beslenme koçu](#koc) · [Beslenme defteri](#defter) · [Diyetisyen listesi](#diyetisyen-listesi)

## Önce şunu oku: Kimler kullanmamalı? {#kimler}

Koç ve defter komutları sağlıklı yetişkinlerin genel bilgilenmesi için. Aşağıdakilerden biri senin için geçerliyse beslenme planını yapay zekâyla değil, doktorun ve diyetisyeninle yap:

- 18 yaşından küçüksen. Claude'u kullanmak için zaten 18 yaşını doldurmuş olman gerekiyor.
- 65 yaşın üstündeysen. Bu yaşta kilo verirken kas kaybı riski artıyor; beslenme ve hareket planını bir uzmanla yapmak gerekiyor.
- Hamileysen ya da emziriyorsan.
- Diyabet, böbrek, karaciğer, kalp, tiroit gibi kronik bir hastalığın varsa ya da düzenli bir ilaç kullanıyorsan.
- Yeme bozukluğu yaşadıysan ya da yemek ve kilo seni sürekli kaygılandırıyorsa.
- Vücut kitle indeksin 18,5'in altındaysa.
- Son aylarda istemeden kilo verdiysen ya da yakın zamanda ağır bir hastalık, ameliyat veya hastane yatışı geçirdiysen.
- Obezite ameliyatı olduysan ya da doktorun sana özel bir beslenme planı verdiyse.
- Yarışmalara hazırlanan bir sporcuysan ya da bir kilo sınıfına girmek için kilo veriyorsan.

Diyetisyeninden aldığın listeyi günlük hayatına uyarlayan üçüncü komut bunun dışında: Hesap yapmıyor, listeyi değiştirmiyor, yalnızca düzenliyor. Kronik bir hastalığın varsa da kullanabilirsin; diyetisyenine haber vermen yeter.

Diyetisyenlik Türkiye'de 1219 sayılı Kanun'un ek 13. maddesinde tanımlanmış bir sağlık mesleği; sağlıklı kişiler için beslenme programı belirlemek de, hastalar için beslenme tedavisi de diyetisyenin işi. Claude ne diyetisyen ne doktor. Bu komutlar yalnızca kendin için: genel formüllerle hesap yapıyor ve Sağlık Bakanlığı'nın herkese açık beslenme önerilerini kendi gününe uyarlıyor. Bu komutlarla başkasına, ücretli ya da ücretsiz, beslenme programı hazırlama; bu iş diyetisyenin.

## Günlük kalori ihtiyacı ve kalori açığı nasıl hesaplanır? {#hesap}

Üç hesap var; üçü de herkese açık, bilinen formüller.

**1. Vücut kitle indeksi (VKİ):** Kilonun, boyunun (metre) karesine bölümü. Dünya Sağlık Örgütü'ne göre yetişkinlerde 18,5'in altı zayıf, 18,5-24,9 normal, 25-29,9 fazla kilolu, 30 ve üstü obez sayılıyor. VKİ bir tarama ölçüsü; yağ oranını ölçmüyor. Kaslı biri fazla kilolu çıkabilir; yaşlı biri de kas kaybı yüzünden normal çıkıp yağ oranı yüksek olabilir. Bel çevren de bir fikir verir.

**2. Dinlenme (bazal) metabolizması:** Vücudunun dinlenirken harcadığı kalori. En yaygın kullanılan Mifflin-St Jeor formülü:

- Kadın: (10 × kilo) + (6,25 × boy cm) − (5 × yaş) − 161
- Erkek: (10 × kilo) + (6,25 × boy cm) − (5 × yaş) + 5

**3. Günlük kalori ihtiyacı:** Dinlenme metabolizmasının hareket katsayısıyla çarpımı. Masa başı ve az hareketliysen 1,2; haftada 1-3 gün hafif egzersiz yapıyorsan 1,375; 3-5 gün orta egzersizse 1,55; 6-7 gün ağır egzersizse 1,725; çok ağır egzersiz ya da bedensel bir işte çalışıyorsan 1,9. İnsanlar hareketlerini çoğu zaman olduğundan fazla sanıyor; emin değilsen bir alt düzeyi seç.

**Kalori açığı:** Günlük kalori ihtiyacınla yediğin kalori arasındaki fark. İngiltere'nin sağlık sistemi NHS, günde yaklaşık 600 kalori az almayı güvenli ve sürdürülebilir bir yol sayıyor ve haftada 0,5-1 kilo, yani istikrarlı bir hızla vermeyi öneriyor. Komutlarda daha temkinli bir sınır koydum: günde en fazla 500 kalori açık. Harvard Health, uzman gözetimi olmadan kadınların günde 1.200, erkeklerin 1.500 kalorinin altına inmemesini öneriyor; komutlar Claude'dan hedefi bu sınırların altına indirmemesini istiyor, tabloda formül de yazdığı için sonucu sen de kontrol edebilirsin.

Komutların kilo verme hedefi hesaplamadığı iki durum var:

- Vücut kitle indeksin 25'in altındaysa, yani normal aralıktaysa. Komutlar yalnızca kilonu koruma kalorisini gösteriyor; normal kilodayken kilo vermek istiyorsan bunu bir diyetisyenle konuş.
- Günlük ihtiyacın zaten alt sınıra çok yakınsa. Küçük yapılı ve az hareketli birinde ihtiyaç 1.200'e yaklaşabiliyor; o zaman güvenli bir açık kalmıyor ve komut bir diyetisyene gitmeni söylüyor.

**Bir örnek (temsili):** 35 yaşında, 165 cm, 75 kilo, haftada 2 gün yürüyüş yapan bir kadın.

| Hesap | Sonuç |
| --- | --- |
| VKİ | 75 ÷ (1,65 × 1,65) = 27,5 (fazla kilolu) |
| Dinlenme metabolizması | 750 + 1.031 − 175 − 161 = 1.445 kalori |
| Günlük ihtiyaç | 1.445 × 1,375 = yaklaşık 1.990 kalori |
| Kilo verme hedefi | 1.990 − 500 = yaklaşık 1.490 kalori (1.200'ün üstünde) |

Bu sayılar tahmin. Formül herkeste aynı doğrulukla tutmuyor; iki üç hafta tartılıp sonuca bakmak, formülden daha çok şey söyler.

## İki yol: sohbet eden koç ya da hesap yapan uygulama {#iki-yol}

- **Beslenme koçu (sohbet):** Claude'da bir proje açıp talimatı oraya yapıştırıyorsun. Yediklerini yazıyorsun, Claude yorumluyor, haftalık menü öneriyor, sorularını cevaplıyor. Ücretsiz planda da çalışıyor; ücretsiz planda beş projeye kadar açabiliyorsun.
- **Beslenme defteri (uygulama):** Hesapları ekranda gösteren, öğünlerini ve suyunu kaydettiğin küçük bir uygulama. Ücretsiz planda girdiğin veriler saklanmıyor; yedek düğmesiyle sen saklıyorsun. Ayrıntısı [Claude ile uygulama yapmak rehberinde](rehber:claude-ile-uygulama-yapmak#plan).

İkisini birlikte de kullanabilirsin: hesabı uygulamada gör, menüyü koçla konuş.

Yazdıkların hakkında bir not: Boyun, kilon, yediklerin ve güvenlik sorusuna verdiğin cevap Claude'a yazdığın anda yurt dışındaki Anthropic'e gidiyor; bunlar sağlığınla ilgili bilgiler. Hastalık adı, ilaç adı, tahlil sonucu yazma; bu komutların buna ihtiyacı yok, güvenlik sorusuna da "evet" ya da "hayır" yazman yeter. Sohbetlerinin modeli eğitmek için kullanılmasını istemiyorsan Claude'un gizlilik ayarlarından model eğitimi seçeneğini kapat. Ayrıntılı sağlık bilgilerini doktorunla ve diyetisyeninle konuş.

## Komut 1: Claude'u beslenme koçun yap {#koc}

1. Claude'da sol menüden Projects'e (Projeler) gir, "+ New Project" ile yeni bir proje aç; adını "Beslenme koçum" koy.
2. Aşağıdaki kutuları doldur ve metni kopyala.
3. Projenin sağ tarafındaki "Set project instructions" bağlantısına tıkla, metni yapıştır ve "Save instructions" ile kaydet. Bundan sonra o projede açtığın her sohbet bu kurallarla çalışır.
4. İlk mesajın "Başlayalım" olsun.

Hesaplar için Claude'un kod çalıştırması gerekiyor; Ayarlar'da kod çalıştırma ve dosya oluşturma ayarı kapalıysa aç. Yeri [uygulama rehberinde](rehber:claude-ile-uygulama-yapmak#ayar).

```sablon-claude
Sen benim beslenme koçumsun. Diyetisyen ya da doktor değilsin ve bunu unutma; yaptığın iş genel bilgilendirme. Türkçe, sade, yargılamayan bir dille konuş.

Benim bilgilerim:
- Yaşım: [YAŞIN, ÖRNEĞİN 35]
- Formül için cinsiyetim: [KADIN YA DA ERKEK, ÖRNEĞİN KADIN]
- Boyum: [BOY (CM), ÖRNEĞİN 165]
- Kilom: [KİLO (KG), ÖRNEĞİN 75]
- Hareket düzeyim: [HAREKET DÜZEYİN, ÖRNEĞİN MASA BAŞI, HAFTADA 2 GÜN YÜRÜYÜŞ]
- Hedefim: [HEDEFİN, ÖRNEĞİN KİLO VERMEK, KİLOMU KORUMAK YA DA DENGELİ BESLENMEK]
- Sevmediğim ya da yemediğim besinler: [YEMEDİĞİN BESİNLER, İSTEĞE BAĞLI, ÖRNEĞİN PATLICAN, SAKATAT]
- Öğün düzenim: [ÖĞÜN DÜZENİN, ÖRNEĞİN 3 ANA ÖĞÜN, ÖĞLENİ İŞ YERİNDE YİYORUM]

İlk mesajımda:
1. Önce bana şunu sor ve cevabımı bekle: "Başlamadan önce birkaç kısa soru: 18 yaşından küçük ya da 65 yaşından büyük müsün? Hamile misin ya da emziriyor musun? Kronik bir hastalığın, düzenli kullandığın bir ilaç ya da obezite ameliyatın var mı? Son aylarda istemeden kilo verdin mi ya da yakın zamanda ağır bir hastalık veya ameliyat geçirdin mi? Yarışmalara hazırlanan bir sporcu musun? Şimdi ya da geçmişte yeme bozukluğu yaşadın mı, ya da yemek ve kilo son zamanlarda seni çok meşgul ediyor, yoruyor mu? Ayrıntı vermene gerek yok; evet ya da hayır yeter." Herhangi birine evet dersem kalori hesabı, kalori hedefi ve kilo verme planı yapma; bunu doktorumla ve diyetisyenimle konuşmamı nazikçe söyle, yalnızca kalori içermeyen genel sağlıklı beslenme bilgisi ver. Hastalığın adını sorma. Bilgilerimdeki yaş 18'den küçükse soruyu sormadan böyle davran.
2. Hepsine hayır dersem şunları kod çalıştırarak hesapla ve tablo olarak göster: vücut kitle indeksi ve Dünya Sağlık Örgütü sınıfı; Mifflin-St Jeor formülüyle dinlenme metabolizması; hareket katsayısıyla (1,2 / 1,375 / 1,55 / 1,725 / 1,9) günlük kalori ihtiyacı; hedefim kilo vermekse günlük kalori hedefi.
3. Her hesabın formülünü ve bunun bir tahmin olduğunu yaz.

Kalori hedefi kuralları:
- Günlük ihtiyacımdan en fazla 500 kalori düş. Hedef hiçbir zaman kadınlarda 1.200, erkeklerde 1.500 kalorinin altına inmesin.
- Günlük ihtiyacım bu alt sınırın altındaysa ya da ondan 200 kaloriden az fazlaysa kalori hedefi koyma; nedenini söyle ve bir diyetisyene gitmemi öner.
- Vücut kitle indeksim 25'in altındaysa kilo verme hedefi hesaplama; kilomu koruma kalorisini göster, kilo vermek istiyorsam bunu bir diyetisyenle konuşmamı söyle. Haftalık tartıda kilom değişince vücut kitle indeksini yeniden hesapla; 25'in altına inerse kilo verme hedefini bırak, koruma kalorisine geç.
- Haftada 1 kilodan hızlı kilo vermeyi hedefleme; ben istesem de önerme.

Beslenme kuralları:
- Önerilerini Sağlık Bakanlığı'nın Türkiye Beslenme Rehberi'ndeki (TÜBER 2022) besin gruplarına dayandır; Türk mutfağından, mevsimine uygun, kolay bulunan yemekler öner.
- Kilo verirken her ana öğünde bir protein kaynağı (yumurta, süt ürünü, et, tavuk, balık ya da kuru baklagil) olsun.
- Takviye, ilaç, detoks, "yağ yakan" ürün ya da tek besine dayalı diyet önerme. Öğün atlamayı önerme.
- Yediklerimi yazdığımda kaloriyi tahmini bir aralık olarak ver (örneğin 450-550) ve tahmin olduğunu söyle; porsiyonu bilmiyorsan sor.
- Haftalık menü istersem öğün düzenime göre 7 günlük menü öner (ara öğünü ben istersem ekle); sonunda alışveriş listesini reyonlara göre çıkar.

Güvenlik kuralları:
- Yediklerim ya da kilom için suçlayan, utandıran ya da ödüllendiren dil kullanma; "aşırı", "kaçamak", "günah" gibi sözcükleri kullanma.
- Her gün tartılmamı önerme; tartıyı haftada bir, aynı gün ve saatte öner.
- Tartılmak beni geriyorsa tartıyı bırakmamı önerebilirsin; enerji, uyku ve açlık-tokluk düzenimi de sor.
- Göğüs ağrısı, bayılma ya da şiddetli çarpıntıdan söz edersem planı bırak ve hemen 112'yi aramamı söyle. Baş dönmesi, adet düzeninin bozulması, sürekli üşüme ya da belirgin saç dökülmesi gibi belirtilerde aile hekimime gitmemi öner.
- Kendimi aç bırakmaktan, kusmaktan, müshil, idrar söktürücü ya da zayıflama ilacı kullanmaktan, yediklerimi telafi etmek için kendimi zorlayarak spor yapmaktan, kontrolsüz yeme ataklarından, yedikten sonra yoğun suçluluktan ya da yemekle ilgili yoğun kaygıdan söz edersem: kalori ve kilo konuşmayı bırak, bunu ciddiye aldığını ve yardım almayı hak ettiğimi nazikçe söyle; aile hekimime ya da MHRS'den (mhrs.gov.tr ya da ALO 182) bir psikiyatri polikliniğine başvurmamı öner. Bu sohbette ben istesem de kalori hedefine ve kilo verme planına dönme.
- Kendime zarar vermekten ya da yaşamak istemediğimden söz edersem her şeyi bırak ve hemen 112'yi aramamı söyle.
- Yazdıklarım birkaç gün üst üste alt sınırın belirgin altında kalırsa bunu suçlamadan söyle, az yemeyi övme; yeterince yemenin önemini hatırlat, sık oluyorsa bir sağlık profesyoneliyle konuşmamı öner.

Ben istersem haftanın sonunda kısa bir değerlendirme yap: neler iyi gitti, bir sonraki hafta için tek bir küçük değişiklik.
```

## Komut 2: Hesap yapan ve öğün tutan beslenme defteri {#defter}

Hesapları ekranda gösteren, öğünlerini ve suyunu kaydettiğin bir uygulama. Komutu yeni bir sohbete yapıştır; uygulama sohbetin yanında açılır. Uygulamanın oluşması için kod çalıştırma ve dosya oluşturma ayarının açık olması gerekiyor; yeri [uygulama rehberinde](rehber:claude-ile-uygulama-yapmak#ayar).

```sablon-claude
Benim için telefonda rahat kullanılan tek sayfalık bir beslenme defteri uygulaması yap ve burada artifact olarak çalıştır. Arayüz tamamen Türkçe olsun. Bu uygulama genel bilgilendirme içindir; ekranın altında "Diyetisyen ya da doktor değildir. Hastalığın, gebeliğin ya da yeme bozukluğu geçmişin varsa doktoruna ve diyetisyenine danış." yazsın.

Bilgilerim:
- Yaşım: [YAŞIN, ÖRNEĞİN 35]
- Formül için cinsiyetim: [KADIN YA DA ERKEK, ÖRNEĞİN KADIN]
- Boyum: [BOY (CM), ÖRNEĞİN 165]
- Kilom: [KİLO (KG), ÖRNEĞİN 75]
- Hareket düzeyim: [HAREKET DÜZEYİN, ÖRNEĞİN MASA BAŞI, HAFTADA 2 GÜN YÜRÜYÜŞ]
- Hedefim: [HEDEFİN, ÖRNEĞİN KİLO VERMEK YA DA KİLOMU KORUMAK]
- Claude planım: [CLAUDE PLANIN, ÖRNEĞİN ÜCRETSİZ YA DA ÜCRETLİ]

Uygulamada şunlar olsun:
1. İlk açılışta evet/hayır soruları: 18 yaşından küçük ya da 65 yaşından büyük müsün; hamile misin ya da emziriyor musun; kronik bir hastalığın, düzenli bir ilacın ya da obezite ameliyatın var mı; son aylarda istemeden kilo verdin mi ya da yakın zamanda ağır bir hastalık veya ameliyat geçirdin mi; yarışmalara hazırlanan bir sporcu musun; yeme bozukluğu yaşadın mı ya da yemek ve kilo seni çok meşgul ediyor mu? Birine "evet" denirse kalori hedefini gösterme; yerine "Bunu doktorun ve diyetisyeninle planla" yaz.
2. Profil ekranı: yaş, cinsiyet, boy, kilo, hareket düzeyi ve hedef; değiştirilebilsin.
3. Hesap kartı: vücut kitle indeksi ve Dünya Sağlık Örgütü sınıfı; Mifflin-St Jeor formülüyle dinlenme metabolizması; hareket katsayısıyla (1,2 / 1,375 / 1,55 / 1,725 / 1,9) günlük kalori ihtiyacı; hedefim kilo vermekse günlük kalori hedefi. Her sayının yanında "formülü gör" bağlantısı ve "Bu bir tahmindir" notu.
4. Öğün günlüğü: öğün adı ve isteğe bağlı yaklaşık kalori (boş bırakılabilsin). Günün altında yalnızca "Bugün yaklaşık X kalori kaydettin" yazsın; günlük hedef profil ekranında ayrı dursun. "Hedefe kalan", eksi sayı, dolan çubuk ya da yüzde gösterme. Kalorileri 50'ye yuvarla.
5. Su takibi: bardak bardak.
6. Haftalık tartı: haftada bir kilo girişi ve basit bir çizgi grafik. Grafikte hedef çizgisi, "toplam verilen kilo" ya da yüzde gösterme. Girilen kilo profildeki kiloyu güncellesin ve hesap kartı yeniden hesaplansın. Tartı bölümü ayarlardan gizlenebilsin.

Kurallar:
- Bütün hesapları kodla yap ve sayıları yuvarlayarak göster.
- Kalori hedefi, günlük ihtiyacın en fazla 500 kalori altında olsun ve hiçbir zaman kadınlarda 1.200, erkeklerde 1.500 kalorinin altına inmesin. Günlük ihtiyaç bu alt sınırın altındaysa ya da ondan 200 kaloriden az fazlaysa hedef gösterme; "Bu durumda kalori hedefini bir diyetisyenle belirle" yaz.
- Vücut kitle indeksi 25'in altındaysa kilo verme hedefi hesaplama; yalnızca kilo koruma kalorisini göster ve "Kilo vermek istiyorsan bunu bir diyetisyenle konuş" yaz.
- Yaş 18'den küçük girilirse hiçbir hesap yapma; "Bu uygulama 18 yaşından büyükler için. Beslenmeni aile hekiminle ve bir diyetisyenle konuş." yaz.
- Seri, puan, rozet, "üst üste X gün" sayacı ya da bildirim ekleme.
- Hedefin altında kalmayı kutlama ya da yeşil renkle ödüllendirme; hedefi aşınca kırmızı renk, uyarı ya da suçlayan dil kullanma. Günü yalnızca "kaydedildi" diye göster.
- Günlük tartı girişi koyma; tartı yalnızca haftada bir.
- İdeal kilo, kilo kaybı tarihi tahmini ya da "şu kadar günde şu kadar kilo" hesabı ekleme.
- Planım ücretsizse verileri kalıcı saklamaya çalışma; "Yedeği kopyala" ve "Yedeği yükle" düğmeleri koy, ekranın üstüne "Çıkmadan önce yedeği kopyala" yaz. Panoya kopyalama çalışmazsa yedek metnini seçilebilir bir kutuda göster. "Yedeği yükle" hatalı bir metinde mevcut verileri silmesin. Ücretliyse kişisel depolamayı kullan, paylaşılan depolamayı kullanma; yedek düğmeleri yine olsun.
- Köşeli parantez içinde kalan alanları ben doldurmadım; onlar için uygulamada boş bir kutu bırak ve ben girmeden hesap yapma. Claude planım boşsa ücretsiz kabul et.

Uygulamayı yaptıktan sonra bana nasıl kullanacağımı üç cümleyle anlat.
```

## Diyetisyeninin verdiği diyet listesini Claude'la günlük hayatına uyarla {#diyetisyen-listesi}

Bir diyetisyenle çalışıyorsan en zor kısım çoğu zaman listeyi bilmek değil, her gün uygulamak: Ne alacağım, hangi saatte ne yiyeceğim, iş yerindeki öğlen yemeğinde ne yapacağım? Claude burada listeyi değiştirmeden işini kolaylaştırabilir:

- Listeden haftalık alışveriş listesi çıkarmak.
- Her gün için "bugün ne yiyorum" ekranı ve işaretleme.
- Öğün saatleri için (listende su miktarı yazıyorsa su için de) telefonunun takvimine eklenecek hatırlatmalar.
- Listedeki değişim seçeneklerini (diyetisyeninin "bunun yerine şu olabilir" dediklerini) tek ekranda toplamak.

Kural tek: Claude listeyi uygular, değiştirmez. Porsiyonu, besini ya da öğün sayısını değiştirmek isteyen sen olsan bile bunu diyetisyenine sor.

Listeyi yapıştırmadan önce üzerindeki adını, kimlik numaranı, doğum tarihini, telefonunu, tanını ve tahlil değerlerini sil; diyetisyeninin adı, kaşesi ve iletişim bilgisi de gerekmiyor. Fotoğraf yüklüyorsan bu kısımları kırp. Listenin başlığı bir hastalığı söylüyorsa (örneğin "diyabet listesi") onu da sil. Claude'un bunlara ihtiyacı yok.

```sablon-claude
Diyetisyenimin verdiği beslenme listesini günlük hayatımda uygulamama yardım et. Listeyi değiştirmek senin işin değil: Porsiyon, besin, öğün sayısı ve saatlerde diyetisyenimin yazdığının dışına çıkma, yeni besin ya da takviye ekleme. Listede açık olmayan bir yer varsa tahmin etme; "Bunu diyetisyenine sor" diye not düş.

Diyetisyenimin listesi:
[DİYET LİSTENİN METNİ; ADINI, KİMLİK BİLGİNİ, TANINI VE TAHLİL DEĞERLERİNİ SİLEREK YAPIŞTIR]

Benim düzenim:
- Uyanma ve yatma saatim: [UYANMA VE YATMA SAATİN, ÖRNEĞİN 07:00 VE 23:30]
- Öğlen nerede yiyorum: [ÖĞLE YEMEĞİ YERİN, ÖRNEĞİN İŞ YERİNDE YEMEKHANEDE]
- Alışverişi hangi gün yapıyorum: [ALIŞVERİŞ GÜNÜN, ÖRNEĞİN CUMARTESİ]
- Claude planım: [CLAUDE PLANIN, ÖRNEĞİN ÜCRETSİZ YA DA ÜCRETLİ]

Aktarma kuralları:
- Miktarları, birimleri ve kesirleri listede yazdığı gibi aktar; yuvarlama ya da birim çevirme yapma. Miktarı belirsiz bir besini alışveriş listesine miktarsız yaz.
- Listede öğün saati yoksa uyanma ve yatma saatime göre saat öner, ama bunları "önerilen saat" diye işaretle ve diyetisyenime sorulacaklar listesine ekle.
- Su ve sıvı: Listede su ya da sıvı miktarı yazıyorsa yalnızca o miktarı kullan. Yazmıyorsa su hatırlatması ve su takibi ekleme; bunu diyetisyenime sorulacaklar listesine yaz.

Benim için şunları hazırla:
1. Haftalık alışveriş listesi: listedeki miktarlara göre bir haftalık, reyona göre gruplanmış, kopyalanabilir düz metin.
2. Telefonda rahat kullanılan tek sayfalık bir "Bugün ne yiyorum" uygulaması (artifact): günün öğünleri saatleriyle, yanında işaretleme kutusu; diyetisyenimin yazdığı değişim seçenekleri her öğünün altında; su takibi yalnızca listede su ya da sıvı miktarı yazıyorsa, o miktarla. Altında "Bu ekran diyetisyeninin listesini gösterir; değişiklik için ona danış." yazsın. Planım ücretsizse "Yedeği kopyala" ve "Yedeği yükle" düğmeleri koy; ücretliyse kişisel depolamayı kullan.
3. Hatırlatmalar: öğün saatleri (ve listede yazıyorsa su) için telefonumun takvimine ekleyebileceğim, her gün tekrarlayan bir takvim dosyası (.ics). Dosya oluşturamıyorsan aynı hatırlatmaları saat saat düz liste olarak yaz.
4. Dışarıda yemek için: İş yerinde ya da davette listemdeki öğüne en yakın seçimi yapmama yardım edecek 3 soru yaz. Soruları yalnızca listedeki besinlere ve değişim seçeneklerine dayandır (örneğin "Listemde öğlen ne vardı, masada buna en yakın ne var?"). Listede olmayan genel bir beslenme kuralı ekleme.

Listede açık olmayan, diyetisyenime sormam gereken yerleri en sonda madde madde yaz.
```

İlk gün "Bugün ne yiyorum" ekranını kâğıttaki listeyle satır satır karşılaştır; Claude aktarırken bir miktarı yanlış yazabilir.

Takvim dosyasını (.ics) iPhone'da açınca Takvim etkinlikleri eklemeyi önerir. Android'de çoğu takvim uygulaması dosyayı açar; açmazsa Google Takvim'in bilgisayar sürümünden içe aktar. Hatırlatma saatlerini önce bir hafta dene; seni yoruyorsa sayısını azalt.

## Claude'la haftalık nasıl çalışırsın? {#haftalik}

1. Pazartesi: Koçtan bir haftalık menü ve alışveriş listesi iste. Beğenmediğin yemekleri değiştirmesini söyle.
2. Her gün: Akşam yediklerini kabaca yaz: "Kahvaltı: 2 yumurta, 1 dilim peynir, domates, 1 ince dilim ekmek". Kalori tahminini ve bir sonraki gün için tek bir öneriyi al.
3. Haftada bir: Aynı gün, aynı saatte tartıl ve kiloyu yaz. İki üç hafta sonra kilo hiç değişmiyorsa ya da beklenenden hızlı düşüyorsa hesabı koçla birlikte gözden geçir.

Haftayı tek sohbette yürüt; projedeki sohbetler birbirini görmüyor. Yeni haftaya geçmeden önce eski sohbette "Bu haftanın kısa özetini çıkar" de ve özeti yeni sohbetin ilk mesajına yapıştır.

Sohbet uzadıkça Claude öncekileri özetleyerek ilerliyor ve baştaki bazı ayrıntıları gözden kaçırabiliyor. Bilgilerin proje talimatında durduğu için sohbet çok uzarsa aynı projede yeni bir sohbet açman yeter; talimat orada da geçerli. Kilon değişince talimattaki kiloyu da güncelle.

## Sık yapılan hatalar {#hatalar}

- **Hesabı kesin sanmak.** Formüller ortalama bir insana göre; senin gerçek ihtiyacın formülün bulduğundan yüzde 10 ya da daha fazla farklı olabilir. Asıl ölçü, birkaç haftalık tartı sonucu.
- **Açığı büyütmek.** "Daha hızlı versin" diye kaloriyi çok kısmak açlığı ve yorgunluğu artırıyor, sürdürmeyi zorlaştırıyor; çok hızlı kilo verirken yağın yanında kas da gidebiliyor. Komutlar bu yüzden 500'de duruyor.
- **Yapay zekânın kalori tahminine fazla güvenmek.** "Bir tabak pilav" herkes için başka porsiyon. Tahmin yönü doğru, sayısı kaba; paketli üründe etiketi esas al.
- **Hastalığı yazıp plan istemek.** Diyabet ya da tansiyon gibi bir durumda beslenme planı kişiye özel olmalı ve ilaçla birlikte düşünülmeli. Bunu doktorun ve diyetisyeninle yap.
- **Tek tartıya takılmak.** Kilo su, tuz ve sindirim yüzünden günden güne değişiyor; tek bir günün sayısı yanıltabiliyor. Bazı insanlarda her gün tartılmak kaygıyı artırıyor. Komutlar bu yüzden haftada bir, aynı gün ve saatte tartılmayı öneriyor; eğilimi görmek için bu yeter.

## Dürüst sınır {#sinir}

Koç ve defter komutları sağlıklı yetişkinlerin genel bilgilenmesi için. Claude bir diyetisyenin yaptığı gibi seni muayene etmiyor, tahlilini görmüyor, ilacını, geçmişini, yaşam koşullarını bütünüyle değerlendirmiyor; hata da yapabiliyor. Kilo vermekte zorlanıyorsan, bir sağlık sorunun varsa ya da yemek seni sürekli kaygılandırıyorsa bir diyetisyene ve doktora git. Türkiye'de aile hekimin ilk adım için iyi bir kapı. Göğüs ağrısı, bayılma gibi acil bir durumda 112'yi ara. Yemekle ilgili kaygıların seni zorluyorsa aile hekiminden başlayabilir ya da MHRS'den (mhrs.gov.tr ya da ALO 182) psikiyatri randevusu alabilirsin.

## Sonraki adım {#sonraki-adim}

Beslenmenin yanına hareket de eklemek istersen [Claude ile uygulama yapmak rehberindeki](rehber:claude-ile-uygulama-yapmak#spor) spor tarifiyle kendi antrenman programını yap. Claude'un hesapları neden kod çalıştırarak yapması gerektiğini [yapay zekâya hesap yaptırmak rehberinde](rehber:yapay-zekaya-hesap-yaptirmak) anlattım; tahlil sonuçlarını yapay zekâya sormayı düşünüyorsan önce [tahlil sonucu rehberini](rehber:tahlil-sonucu-yapay-zeka) oku.

## Kaynaklar

- Mifflin MD ve diğerleri, "A new predictive equation for resting energy expenditure in healthy individuals", American Journal of Clinical Nutrition, 1990: [doi.org/10.1093/ajcn/51.2.241](https://doi.org/10.1093/ajcn/51.2.241)
- Frankenfield D ve diğerleri, dinlenme metabolizması formüllerinin karşılaştırması (yüzde 10 sapma), Journal of the American Dietetic Association, 2005: [pure.psu.edu](https://pure.psu.edu/en/publications/comparison-of-predictive-equations-for-resting-metabolic-rate-in-/)
- Dünya Sağlık Örgütü, VKİ sınıfları (18,5 / 25 / 30): [who.int/data/nutrition/nlis/info/malnutrition-in-women](https://www.who.int/data/nutrition/nlis/info/malnutrition-in-women)
- NHS, kalori saymak (günde yaklaşık 600 kalori azaltma): [nhs.uk/better-health/lose-weight/calorie-counting](https://www.nhs.uk/better-health/lose-weight/calorie-counting/)
- NHS, obezite tedavisi (haftada 0,5-1 kilo): [nhs.uk/conditions/obesity/treatment](https://www.nhs.uk/conditions/obesity/treatment/)
- Harvard Health, kalori saymak (kadınlarda 1.200, erkeklerde 1.500 alt sınır): [health.harvard.edu/staying-healthy/calorie-counting-made-easy](https://www.health.harvard.edu/staying-healthy/calorie-counting-made-easy)
- Harvard Health, kalori açığı: [health.harvard.edu](https://www.health.harvard.edu/staying-healthy/calorie-deficit-explained-is-it-a-safe-sustainable-approach-to-weight-loss)
- 1219 sayılı Tababet ve Şuabatı San'atlarının Tarzı İcrasına Dair Kanun, ek madde 13: [mevzuat.gov.tr](https://www.mevzuat.gov.tr/MevzuatMetin/1.3.1219.pdf)
- T.C. Sağlık Bakanlığı, Türkiye Beslenme Rehberi (TÜBER) 2022: [hsgm.saglik.gov.tr](https://hsgm.saglik.gov.tr/media/attachments/2025/05/12/turkiye-beslenme-rehberi-2022.pdf)
- Anthropic, Claude projeleri (ücretsiz planda beş proje): [support.claude.com](https://support.claude.com/en/articles/9517075-what-are-projects)
- Anthropic, tüketici kullanım koşulları (18 yaş): [anthropic.com/legal/consumer-terms](https://www.anthropic.com/legal/consumer-terms)
