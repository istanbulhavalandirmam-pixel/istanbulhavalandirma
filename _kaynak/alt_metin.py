# -*- coding: utf-8 -*-
"""Alt hizmet kategorileri (2026-12-03): ughavalandirma.com menüsü + sektör araştırmasından.
Genel teknik bilgi; firmaya ait ek iddia yok. Filtre/toz toplama işleri kartvizitte ayrıca yazmıyor → Ümit Bey'e teyit ettirilecek."""

# slug, başlık, kısa ad, ikon, kart açıklaması, üst hizmet
ALT_HIZMETLER = [
    ("endustriyel-havalandirma", "Endüstriyel Havalandırma", "Endüstriyel", "fabrika",
     "Fabrika ve atölyelerde duman, toz, buhar ve ısının kaynağından tahliyesi.", "havalandirma-sistemleri"),
    ("restoran-mutfak-havalandirmasi", "Restoran ve Mutfak Havalandırması", "Restoran mutfağı", "tencere",
     "Egzoz, taze hava ve filtreyi birlikte planlayan ticari mutfak havalandırması.", "havalandirma-sistemleri"),
    ("otopark-havalandirmasi", "Otopark Havalandırması", "Otopark", "araba",
     "Kapalı otoparklarda kanallı ya da jet fanlı egzoz gazı tahliyesi.", "havalandirma-sistemleri"),
    ("hucreli-fan", "Hücreli Fan ve Aspiratör", "Hücreli fan", "fan",
     "Ses yalıtımlı kabin içinde çalışan, mutfak ve endüstri için hücreli fanlar.", "havalandirma-sistemleri"),
    ("menfez-sistemleri", "Menfez ve Difüzör Sistemleri", "Menfez", "menfez",
     "Havayı odaya eşit ve sessiz dağıtan menfez, difüzör ve panjurlar.", "havalandirma-sistemleri"),
    ("toz-toplama-sistemleri", "Toz Toplama Sistemleri", "Toz toplama", "toz",
     "Ahşap, mermer, metal ve kumlama işlerinde tozu kaynağında emen filtreli sistemler.", "havalandirma-sistemleri"),
    ("elektrostatik-filtre", "Elektrostatik Filtre Sistemleri", "Elektrostatik filtre", "filtre",
     "Baca dumanı ve yağ buharını elektrik alanıyla tutarak koku ve duman şikâyetini azaltan filtreler.", "havalandirma-sistemleri"),
    ("sulu-filtre", "Sulu Filtre Sistemleri", "Sulu filtre", "damla",
     "Mangal, ızgara ve kömürlü fırınlarda dumanı ve kıvılcımı su ile tutan filtre üniteleri.", "havalandirma-sistemleri"),
    ("baca-sistemleri", "Baca Sistemleri", "Baca", "baca",
     "Paslanmaz, galvaniz ve çift cidarlı izoleli baca imalatı ve montajı.", "baca-davlumbaz"),
    ("davlumbaz-sistemleri", "Davlumbaz Sistemleri", "Davlumbaz", "davlumbaz",
     "Duvar tipi, ada tipi ve kompanzasyonlu paslanmaz davlumbaz imalatı.", "baca-davlumbaz"),
]

ALT_METIN = {
"endustriyel-havalandirma": {
    "title": "Endüstriyel Havalandırma İstanbul | Fabrika ve Atölye | Bin-Kar",
    "desc": "Fabrika, atölye ve depolarda kaynak dumanı, toz, boya buharı ve ısı tahliyesi için endüstriyel havalandırma: kanal, fan, çatı aspiratörü. İstanbul geneli keşif.",
    "h1": "Endüstriyel Havalandırma",
    "giris": "Üretim alanında oluşan duman, toz, buhar ve ısıyı çalışanlara ulaşmadan kaynağında yakalayıp dışarı atan; yerine kontrollü temiz hava veren sistemler kuruyoruz.",
    "bolumler": [
        ("İki temel yaklaşım", [
            "<strong>Lokal emiş:</strong> kaynak masası, taşlama tezgâhı, boya kabini gibi noktaların hemen üstünden kirli havanın emilmesi. Kirlilik salona yayılmadan alınır.",
            "<strong>Genel havalandırma:</strong> salonun tamamındaki havanın çatı fanları, duvar aspiratörleri ve temiz hava panjurlarıyla düzenli değiştirilmesi.",
            "Çoğu tesiste ikisi birlikte kullanılır: yoğun kirlilik noktadan, ısı ve genel bayatlık salondan alınır.",
        ]),
        ("Sık karşılaşılan ihtiyaçlar", [
            "Kaynak ve kesim dumanı",
            "Boya, tiner ve solvent buharı",
            "Tekstil ve konfeksiyonda ütü buharı ve hav tozu",
            "Fırın, pres ve makinelerden yayılan ısı",
            "Depolarda nem ve bayat hava",
        ]),
    ],
    "sss": [
        ("Atölyemde sadece duvara aspiratör takmak yeterli mi?", "Kirlilik tek bir noktadan geliyorsa o noktaya lokal emiş çok daha etkilidir. Duvar aspiratörü genel havayı değiştirir ama kaynak masasındaki dumanı çalışanın yüzünden geçirmeden alamaz. Keşifte hangi yöntemin uygun olduğuna birlikte bakarız."),
        ("Temiz hava girişi neden gerekli?", "Dışarı atılan havanın yerine kontrollü hava girmezse mekân vakumda kalır; fanlar verimsiz çalışır, kapılar zor açılır ve hava kapı aralıklarından rastgele girer."),
        ("Üretim durmadan montaj yapılabilir mi?", "Çoğu işte montaj bölüm bölüm planlanarak üretimi en az etkileyecek şekilde yapılabilir; gerekirse hafta sonu ya da mesai dışı çalışılır."),
    ],
},
"restoran-mutfak-havalandirmasi": {
    "title": "Restoran Mutfak Havalandırması İstanbul | Egzoz + Taze Hava | Bin-Kar",
    "desc": "Restoran, kafe ve otel mutfakları için davlumbaz, egzoz kanalı, taze hava ve filtreyi birlikte planlayan mutfak havalandırma sistemi. İstanbul geneli keşif.",
    "h1": "Restoran ve Mutfak Havalandırması",
    "giris": "Ticari mutfakta iyi bir havalandırma yalnızca davlumbazdan ibaret değildir: egzoz, taze hava, filtreleme ve salon dengesi birlikte kurulduğunda mutfak serin kalır, koku salona ve komşulara yayılmaz.",
    "bolumler": [
        ("Sistemin parçaları", [
            "Pişirme hattına göre ölçülen <strong>davlumbaz</strong> ve yağ tutucu filtreler.",
            "Davlumbazdan çatıya kadar <strong>egzoz kanalı</strong> ve <strong>hücreli egzoz fanı</strong>.",
            "Atılan havanın yerine verilen <strong>taze hava (temiz hava) hattı</strong>.",
            "Koku ve duman hassasiyeti olan yerlerde <strong>elektrostatik ya da sulu filtre</strong>.",
        ]),
        ("Mutfak ile salon dengesi", [
            "Mutfak salona göre hafif negatif basınçta tutulursa koku salona geçmez.",
            "Taze hava eksik kalırsa salonun kapısı ıslık çalar, mutfakta baca çekmez.",
            "Salon kliması ve mutfak egzozu birlikte düşünülmezse kışın salon soğur, yazın klima yetmez.",
        ]),
    ],
    "sss": [
        ("Mutfağımız çok sıcak, sebebi ne olabilir?", "Genellikle egzozun yetersiz kalması ya da taze hava girişinin olmaması. Isı davlumbazın dışına taşıyorsa davlumbaz ölçüsü veya fan debisi yetmiyor demektir."),
        ("Salona yemek kokusu geliyor, ne yapılmalı?", "Mutfağın salona göre basınç dengesi kontrol edilir; egzoz ve taze hava miktarları buna göre ayarlanır."),
        ("Yeni açacağımız restoran için ne zaman görüşmeliyiz?", "Dekorasyon başlamadan, mutfak yerleşimi netleşir netleşmez. Kanal güzergâhı asma tavan ve cephe kararlarını etkiler."),
    ],
},
"otopark-havalandirmasi": {
    "title": "Otopark Havalandırması İstanbul | Jet Fan ve Kanallı Sistem | Bin-Kar",
    "desc": "Kapalı otoparklar için kanallı ve jet fanlı havalandırma, CO sensörüyle kontrol, egzoz fanı ve kanal montajı. Site ve iş merkezlerine İstanbul geneli keşif.",
    "h1": "Otopark Havalandırması",
    "giris": "Kapalı otoparklarda araç egzozundan çıkan karbonmonoksit ve gazlar birikir. Bunları düzenli tahliye eden kanallı ya da jet fanlı havalandırma sistemlerinin kurulum ve bakımını yapıyoruz.",
    "bolumler": [
        ("Sistem tipleri", [
            "<strong>Kanallı sistem:</strong> tavan boyunca uzanan kanallar ve emiş menfezleriyle egzozun ana fana taşınması.",
            "<strong>Jet fanlı sistem:</strong> tavana asılan jet fanlar havayı egzoz noktasına doğru iter; kanal ihtiyacı azalır, tavan yüksekliği korunur.",
            "<strong>CO sensörlü kontrol:</strong> fanlar gaz seviyesine göre devreye girer, gereksiz çalışma ve enerji tüketimi azalır.",
        ]),
        ("Dikkat edilmesi gerekenler", [
            "Temiz hava giriş noktaları ile egzoz çıkışları birbirinden uzak planlanır.",
            "Yangın anında duman tahliyesi işlevi olan sistemler bina projesine ve yönetmeliğe uygun projelendirilir; uygulama bu projeye göre yapılır.",
            "Fanların ve sensörlerin düzenli bakımı sistemin gerçekten çalıştığından emin olmanın tek yoludur.",
        ]),
    ],
    "sss": [
        ("Mevcut otopark fanlarımız çalışmıyor, bakım yapıyor musunuz?", "Evet; fan, motor, kanal ve menfezler kontrol edilir, arızalı parçaların değişimi veya onarımı yapılır."),
        ("Jet fan mı kanallı sistem mi daha iyi?", "Tavan yüksekliği, otopark planı ve bütçeye göre değişir. Jet fanlı sistem kanal ihtiyacını azaltır; kanallı sistem bazı planlarda daha uygun olabilir. Keşifte ve projeye göre karar verilir."),
    ],
},
"hucreli-fan": {
    "title": "Hücreli Fan ve Hücreli Aspiratör İstanbul | Mutfak ve Endüstri | Bin-Kar",
    "desc": "Restoran mutfakları ve endüstriyel tesisler için ses yalıtımlı hücreli fan ve hücreli aspiratör seçimi, montajı ve değişimi. İstanbul geneli keşif.",
    "h1": "Hücreli Fan ve Aspiratör",
    "giris": "Hücreli fan, fan ve motorun ses yalıtımlı bir kabin içine yerleştirildiği tiptir. Mutfak egzozunda ve endüstriyel tesislerde hem sessiz hem güçlü çalıştığı için sık tercih edilir.",
    "bolumler": [
        ("Neden hücreli fan?", [
            "<strong>Daha sessiz:</strong> kabin içindeki yalıtım fan sesini önemli ölçüde azaltır; komşu şikâyetini önler.",
            "<strong>Sıcak ve yağlı havaya uygun:</strong> kayış-kasnaklı modellerde motor hava akışının dışında kalır.",
            "<strong>Kolay bakım:</strong> kapağı açılarak fan, kayış ve motora ulaşılır.",
            "Çatıya, teras ya da balkona ve teknik odaya yerleştirilebilir.",
        ]),
        ("Doğru seçim için", [
            "Gereken debi davlumbaz ya da mekân ölçüsüne göre hesaplanır.",
            "Kanal uzunluğu ve dirsek sayısı fanın yenmesi gereken basıncı belirler.",
            "Fan, titreşim takozları ve esnek bağlantıyla binadan yalıtılarak monte edilir.",
        ]),
    ],
    "sss": [
        ("Eski fanımız çok ses yapıyor, hücreli fana geçebilir miyiz?", "Çoğu durumda evet. Mevcut kanala uygun ölçüde hücreli fan seçilip montaj yeri ve bağlantıları yenilenir."),
        ("Hücreli fan nereye konmalı?", "Genelde kanalın sonuna, çatıya ya da dış ortama yakın bir noktaya konur. Bu sayede kanalın büyük kısmı emişte kalır ve koku iç mekâna sızmaz."),
    ],
},
"menfez-sistemleri": {
    "title": "Menfez ve Difüzör Sistemleri İstanbul | Havalandırma Menfezi | Bin-Kar",
    "desc": "Lineer menfez, kare tavan difüzörü, yönlendiricili menfez, damper ve dış hava panjuru montajı. Havayı eşit ve sessiz dağıtan çözümler, İstanbul geneli.",
    "h1": "Menfez ve Difüzör Sistemleri",
    "giris": "Kanalla taşınan havanın odaya nasıl verileceğini menfezler belirler. Doğru tip ve ölçüde menfez seçilmezse hava rahatsız edici şekilde üfler, ses yapar ya da odanın bir köşesine hiç ulaşmaz.",
    "bolumler": [
        ("Menfez tipleri", [
            "<strong>Lineer menfez:</strong> asma tavan ve duvar boyunca ince, uzun çıkışlar; modern iç mekânlar için.",
            "<strong>Kare / yuvarlak tavan difüzörü:</strong> havayı dört yöne yayarak ofis ve mağazalarda eşit dağılım sağlar.",
            "<strong>Yönlendiricili menfez:</strong> kanatları ayarlanabilen duvar ve kanal menfezleri.",
            "<strong>Emiş ve transfer menfezleri:</strong> kirli havanın toplanması ve odalar arası hava geçişi.",
            "<strong>Dış hava panjuru ve damperler:</strong> yağmur ve kuş korumalı dış cephe çıkışları, debi ayarı.",
        ]),
        ("Seçimde dikkat edilenler", [
            "Menfez ölçüsü geçen hava miktarına göre seçilir; küçük menfez ses ve rahatsız edici üfleme demektir.",
            "Menfezlerin yeri insanların oturduğu-çalıştığı noktalara doğrudan hava vurmayacak şekilde planlanır.",
            "Görünür menfezlerde renk ve tip iç mimariyle uyumlu seçilir.",
        ]),
    ],
    "sss": [
        ("Menfezden ıslık sesi geliyor, neden?", "Genelde menfez geçen havaya göre küçük kalmıştır ya da damper fazla kısılmıştır. Ölçü ve ayar kontrol edilerek çözülür."),
        ("Sadece menfez değişimi yapıyor musunuz?", "Evet; mevcut kanala uygun yeni menfez ve difüzör montajı yapılabilir."),
    ],
},
"toz-toplama-sistemleri": {
    "title": "Toz Toplama Sistemleri İstanbul | Atölye Toz Emme | Bin-Kar",
    "desc": "Ahşap, mermer, metal taşlama ve kumlama atölyeleri için emiş ağzı, kanal, siklon ve filtreli toz toplama sistemleri. İstanbul geneli keşif.",
    "h1": "Toz Toplama Sistemleri",
    "giris": "Kesim, zımpara, taşlama ve kumlama gibi işlerde oluşan tozu makinenin hemen yanından emip filtrede tutan, temizlenmiş havayı dışarı ya da tekrar içeri veren sistemler kuruyoruz.",
    "bolumler": [
        ("Sistemin parçaları", [
            "Her makineye özel <strong>emiş ağzı ve davlumbaz</strong>.",
            "Toz taşımaya uygun hızda tasarlanan <strong>emiş kanalları</strong> ve klapeler.",
            "Kaba tozu ayıran <strong>siklon</strong> (gerektiğinde).",
            "İnce tozu tutan <strong>torbalı ya da kartuşlu filtre</strong> ünitesi.",
            "Sistemi çalıştıran <strong>emiş fanı</strong>.",
        ]),
        ("Uygulama alanları", [
            "Mobilya ve ahşap atölyeleri",
            "Mermer, granit ve taş işleme",
            "Metal taşlama, zımpara ve kesim",
            "Kumlama ve yüzey hazırlama",
            "Toz ürün dolum ve paketleme alanları",
        ]),
    ],
    "sss": [
        ("Toz kanalı neden normal havalandırma kanalından farklı?", "Tozun kanal içinde çökmemesi için hava hızı daha yüksek tutulur; dirsekler geniş açılı yapılır ve aşınmaya karşı uygun sac kalınlığı seçilir."),
        ("Filtrelerin temizliği nasıl yapılıyor?", "Sisteme göre değişir; kartuşlu filtrelerde basınçlı hava ile otomatik silkeleme, torbalı filtrelerde mekanik silkeleme ya da periyodik değişim yapılır."),
    ],
},
"elektrostatik-filtre": {
    "title": "Elektrostatik Filtre Sistemleri İstanbul | Baca Duman ve Koku | Bin-Kar",
    "desc": "Restoran bacalarında duman, yağ buharı ve koku şikâyetine karşı elektrostatik filtre ünitesi montajı. Atölyelerde yağ buharı tutma. İstanbul geneli keşif.",
    "h1": "Elektrostatik Filtre Sistemleri",
    "giris": "Elektrostatik filtre, havadaki duman ve yağ parçacıklarını elektrik yüküyle tutar. Restoran bacalarından çıkan duman ve kokunun komşulara ulaşmasını azaltmak için en sık kullanılan çözümlerden biridir.",
    "bolumler": [
        ("Nasıl çalışır?", [
            "Baca havası önce kaba yağ filtresinden geçer.",
            "İyonizasyon bölümünde parçacıklar elektrik yükü kazanır.",
            "Toplayıcı plakalarda yüklü parçacıklar tutulur; temizlenmiş hava fana ve bacaya geçer.",
            "Koku hassasiyeti yüksek yerlerde ünitenin arkasına ek koku filtresi eklenebilir.",
        ]),
        ("Nerelerde kullanılır?", [
            "Konut altındaki restoran, kebapçı ve ızgara salonları",
            "Bacanın kısa tutulmak zorunda olduğu, çatıya çıkılamayan işletmeler",
            "CNC ve tezgâhlarda yağ buharı (yağ sisi) oluşan atölyeler",
        ]),
    ],
    "sss": [
        ("Elektrostatik filtre bakımı nasıl yapılır?", "Toplayıcı hücreler belirli aralıklarla sökülüp yıkanır. Aralık, pişirme yoğunluğuna göre değişir; ihmal edilirse verim düşer."),
        ("Elektrostatik filtre kokuyu tamamen keser mi?", "Duman ve yağ parçacıklarını büyük ölçüde tutar; koku için ünitenin yanında aktif karbon gibi ek koku filtreleri kullanılabilir. Beklenti keşifte işletmenin durumuna göre netleştirilir."),
    ],
},
"sulu-filtre": {
    "title": "Sulu Filtre Sistemleri İstanbul | Mangal ve Ocakbaşı Bacası | Bin-Kar",
    "desc": "Mangal, ocakbaşı, ızgara ve kömürlü fırınlar için dumanı, kurumu ve kıvılcımı su ile tutan sulu filtre ünitesi montajı. İstanbul geneli keşif.",
    "h1": "Sulu Filtre Sistemleri",
    "giris": "Sulu filtre, baca havasını su perdesi ya da su püskürtmesinden geçirerek duman, kurum ve yağ parçacıklarını tutar. Kömür ve odun kullanılan ocaklarda kıvılcımı da söndürdüğü için tercih edilir.",
    "bolumler": [
        ("Nerelerde kullanılır?", [
            "Ocakbaşı, mangal ve kömür ızgara yapan restoranlar",
            "Odun ve kömürlü pide-lahmacun fırınları",
            "Yoğun duman ve kurum çıkan pişirme hatları",
        ]),
        ("Avantajları ve dikkat edilecekler", [
            "Kıvılcımı bacaya ulaşmadan söndürür, kanal içinde kurum birikmesini azaltır.",
            "Su seviyesi, pompa ve nozullar düzenli kontrol edilmelidir.",
            "Ünitenin su bağlantısı ve atık su gideri montaj öncesi planlanır.",
        ]),
    ],
    "sss": [
        ("Sulu filtre mi elektrostatik filtre mi?", "Kömür ve odun kullanılan, kıvılcım ve kurum çıkan ocaklarda sulu filtre; gazlı ocak ve yağ dumanı ağırlıklı mutfaklarda genellikle elektrostatik filtre öne çıkar. Bazı işletmelerde ikisi birlikte kullanılır."),
        ("Sulu filtrenin suyu ne sıklıkla değişir?", "Kullanım yoğunluğuna bağlıdır; kirlenen su ve dipte biriken tortu düzenli boşaltılmalıdır."),
    ],
},
"baca-sistemleri": {
    "title": "Baca Sistemleri İstanbul | Paslanmaz ve İzoleli Baca İmalatı | Bin-Kar",
    "desc": "Paslanmaz, galvaniz ve çift cidarlı izoleli baca imalatı ve montajı: restoran, kazan ve jeneratör bacaları, çatı çıkışı ve baca şapkası. İstanbul geneli.",
    "h1": "Baca Sistemleri",
    "giris": "Mutfak, kazan, fırın ve jeneratör gibi kaynaklardan çıkan sıcak gaz ve dumanı güvenle çatı üstüne taşıyan baca hatlarını ölçüye göre imal ediyor ve monte ediyoruz.",
    "bolumler": [
        ("Baca türleri", [
            "<strong>Paslanmaz baca:</strong> nemli ve yağlı gazlar için uzun ömürlü çözüm.",
            "<strong>Çift cidarlı izoleli baca:</strong> iki kat sac arasında yalıtım; dış yüzey daha az ısınır, yoğuşma azalır.",
            "<strong>Galvaniz baca kanalı:</strong> uygun kullanım alanlarında ekonomik seçenek.",
            "Baca şapkası, yağmurluk, kelepçe, duvar ve çatı geçiş parçaları.",
        ]),
        ("Montajda dikkat edilenler", [
            "Baca çıkışı çatıdan ve çevre binalardan yeterince yüksek, komşu pencerelerden uzak yapılır.",
            "Yatay hatlar kısa, dirsekler az tutulur; temizlik kapakları erişilebilir yerde bırakılır.",
            "Sıcak baca ile yanıcı malzemeler arasında mesafe ve yalıtım gözetilir.",
            "Dış cephedeki bacalar rüzgâra karşı uygun aralıklarla sabitlenir.",
        ]),
    ],
    "sss": [
        ("Binanın dışından baca çıkarmak mümkün mü?", "Cephe ve çatı durumu ile bina yönetiminin onayına bağlıdır. Keşifte uygun güzergâhı birlikte belirleriz."),
        ("Eski bacam paslandı, sadece bir bölümünü değiştirebilir miyiz?", "Sağlam kalan kısımlar uygunsa yalnızca bozuk bölümler değiştirilebilir; bağlantı noktalarının uyumu yerinde kontrol edilir."),
    ],
},
"davlumbaz-sistemleri": {
    "title": "Davlumbaz Sistemleri İstanbul | Endüstriyel Mutfak Davlumbazı | Bin-Kar",
    "desc": "Restoran ve endüstriyel mutfaklar için ölçüye özel paslanmaz davlumbaz: duvar tipi, ada tipi, kompanzasyonlu davlumbaz ve yağ filtreleri. İstanbul geneli.",
    "h1": "Davlumbaz Sistemleri",
    "giris": "Ocak, fritöz, ızgara ve fırının üstünde oluşan buhar, yağ ve dumanı yakalayan davlumbazı, mutfağınızın ölçüsüne ve pişirme hattına göre paslanmaz sacdan imal ediyoruz.",
    "bolumler": [
        ("Davlumbaz tipleri", [
            "<strong>Duvar tipi:</strong> duvara dayalı pişirme hatları için, en yaygın tip.",
            "<strong>Ada tipi:</strong> mutfağın ortasındaki pişirme adaları için dört yönü açık davlumbaz.",
            "<strong>Kompanzasyonlu davlumbaz:</strong> temiz havanın bir kısmını davlumbazın kendisinden veren, mutfağın ısınmasını ve enerji kaybını azaltan tip.",
            "<strong>Fırın ve bulaşık davlumbazı:</strong> buhar ağırlıklı alanlar için.",
        ]),
        ("Detaylar", [
            "Sökülüp yıkanabilen <strong>labirent tipi yağ filtreleri</strong>.",
            "İsteğe bağlı davlumbaz içi aydınlatma.",
            "Yağın damlamaması için toplama oluğu ve boşaltma musluğu.",
            "Ocak hattından her yönde taşacak şekilde ölçülendirme.",
        ]),
    ],
    "sss": [
        ("Davlumbaz filtreleri ne sıklıkla temizlenmeli?", "Yoğun kullanılan mutfaklarda sık aralıklarla yıkanmalıdır. Yağlı filtre hem çekişi düşürür hem yangın riskini artırır."),
        ("Mevcut davlumbazımızı büyütebilir misiniz?", "Duruma göre ek modül yapılabilir ya da yeni ölçüde davlumbaz imal edilir; fan ve kanalın yeni davlumbaza yetip yetmediği de kontrol edilir."),
    ],
},
}

# ilçe profili -> ilçe sayfasında gösterilecek alt hizmet bağlantıları
PROFIL_ALT = {
    "sanayi": ["endustriyel-havalandirma", "toz-toplama-sistemleri", "hucreli-fan", "baca-sistemleri", "menfez-sistemleri"],
    "ticari": ["restoran-mutfak-havalandirmasi", "davlumbaz-sistemleri", "elektrostatik-filtre", "sulu-filtre", "hucreli-fan"],
    "ofis":   ["menfez-sistemleri", "restoran-mutfak-havalandirmasi", "otopark-havalandirmasi", "elektrostatik-filtre", "davlumbaz-sistemleri"],
    "konut":  ["otopark-havalandirmasi", "menfez-sistemleri", "davlumbaz-sistemleri", "baca-sistemleri", "restoran-mutfak-havalandirmasi"],
    "sahil":  ["restoran-mutfak-havalandirmasi", "baca-sistemleri", "davlumbaz-sistemleri", "menfez-sistemleri", "otopark-havalandirmasi"],
}
