# -*- coding: utf-8 -*-
"""Bin-Kar Havalandırma – site verisi.
Teyitli bilgiler yalnızca kartvizitten: firma adı, yetkili, telefon, adres, 7 hizmet başlığı.
Yıl, proje sayısı, sertifika, fiyat, garanti, yorum İDDİASI YOK — eklemeden önce kullanıcıdan teyit al."""

FIRMA = {
    "ad": "Bin-Kar Havalandırma",
    "kisa": "Bin-Kar",
    "yetkili": "Ümit Bingöl",
    "alan": "https://istanbulhavalandirma.com.tr",
    "tel_goster": "0539 229 03 58",
    "tel": "+905392290358",
    "wa": "905392290358",  # WhatsApp aynı numara (kullanıcı teyitli 2026-12-03)
    "adres_satir": "Mehmet Akif Mah. Aşık Veysel Cad. Şair Ahmet Sk. No:7",
    "adres_ilce": "Küçükçekmece / İkitelli",
    "adres_il": "İstanbul",
    "gtm": "",  # GTM kimliği gelince yazılacak
    "ga4": "G-0H288NRKYG",  # GA4 ölçüm kimliği
    "aw": "AW-18610988724",  # Google Ads 265-754-9294
    "aw_tel": "hRNmCMWtssQdELTNtKpF",  # Telefon tıklama
    "aw_wa": "qD6PCMitssQdELTNtKpF",  # WhatsApp tıklama
}

# slug, başlık, kısa ad, ikon, kart açıklaması
HIZMETLER = [
    ("havalandirma-sistemleri", "Havalandırma Sistemleri", "Havalandırma", "fan",
     "Fabrika, atölye, restoran, otopark ve ofisler için kanal, fan ve menfez uygulamaları."),
    ("baca-davlumbaz", "Baca ve Davlumbaz", "Baca & davlumbaz", "baca",
     "Restoran ve endüstriyel mutfaklar için davlumbaz, baca kanalı ve egzoz fanı imalatı ve montajı."),
    ("klima-sistemleri", "Klima Sistemleri", "Klima", "klima",
     "Ev, mağaza ve ofisler için klima montajı, taşıma, bakım ve kanal tipi klima uygulamaları."),
    ("sogutma-sistemleri", "Soğutma Sistemleri", "Soğutma", "kar",
     "İşyerleri ve geniş hacimli alanlar için soğutma çözümleri ve hava dağıtım kanalları."),
    ("isitma-sistemleri", "Isıtma Sistemleri", "Isıtma", "alev",
     "Atölye, depo ve işyerleri için sıcak hava dağıtımı ve ısıtma sistemleri uygulamaları."),
    ("izolasyon", "Kanal ve Baca İzolasyonu", "İzolasyon", "katman",
     "Havalandırma kanalı, baca ve tesisat hatlarında ısı ve ses izolasyonu."),
    ("sac-kaplama", "Sac Kaplama ve Kanal İmalatı", "Sac kaplama", "sac",
     "Galvaniz ve paslanmaz sac ile kanal imalatı, baca kaplama ve özel ölçü sac işleri."),
]

# profil -> (öne çıkan hizmet sırası, kısa mekân tarifi)
PROFIL = {
    "sanayi":  (["havalandirma-sistemleri", "sac-kaplama", "isitma-sistemleri", "izolasyon", "baca-davlumbaz", "sogutma-sistemleri", "klima-sistemleri"],
                "fabrika, atölye ve depolar"),
    "ticari":  (["baca-davlumbaz", "havalandirma-sistemleri", "klima-sistemleri", "izolasyon", "sac-kaplama", "sogutma-sistemleri", "isitma-sistemleri"],
                "restoran, kafe ve dükkânlar"),
    "ofis":    (["klima-sistemleri", "havalandirma-sistemleri", "sogutma-sistemleri", "baca-davlumbaz", "izolasyon", "isitma-sistemleri", "sac-kaplama"],
                "ofis, plaza ve mağazalar"),
    "konut":   (["havalandirma-sistemleri", "klima-sistemleri", "baca-davlumbaz", "isitma-sistemleri", "izolasyon", "sogutma-sistemleri", "sac-kaplama"],
                "apartman, site ve işyerleri"),
    "sahil":   (["klima-sistemleri", "havalandirma-sistemleri", "baca-davlumbaz", "izolasyon", "isitma-sistemleri", "sogutma-sistemleri", "sac-kaplama"],
                "villa, müstakil ev ve işletmeler"),
}

# slug, ad, bulunma eki, yaka, profil, mahalleler, ilçeye özel not
ILCELER = [
    # Avrupa Yakası
    ("arnavutkoy", "Arnavutköy", "Arnavutköy'de", "Avrupa", "sanayi", ["Hadımköy", "Taşoluk", "Haraççı", "Bolluca", "Durusu"],
     "Hadımköy çevresindeki fabrika ve lojistik depoları geniş hacimli alanlar için güçlü havalandırma ve ısıtma ihtiyacı doğuruyor; yeni konut sitelerinde ise otopark ve ortak alan havalandırması öne çıkıyor."),
    ("avcilar", "Avcılar", "Avcılar'da", "Avrupa", "ticari", ["Ambarlı", "Cihangir", "Denizköşkler", "Firuzköy", "Gümüşpala", "Üniversite"],
     "Üniversite çevresindeki yoğun kafe ve restoran dokusu davlumbaz ve baca işlerini, Ambarlı tarafındaki depolar ise endüstriyel havalandırmayı gündeme getiriyor."),
    ("bagcilar", "Bağcılar", "Bağcılar'da", "Avrupa", "sanayi", ["Güneşli", "Kirazlı", "Mahmutbey", "Yenimahalle", "Demirkapı", "Fevzi Çakmak"],
     "Güneşli ve Mahmutbey'deki matbaa, tekstil ve imalat atölyeleri toz, ısı ve koku tahliyesi için kanal ve fan sistemlerine ihtiyaç duyuyor."),
    ("bahcelievler", "Bahçelievler", "Bahçelievler'de", "Avrupa", "ticari", ["Yenibosna", "Şirinevler", "Soğanlı", "Kocasinan", "Siyavuşpaşa", "Çobançeşme"],
     "Yenibosna'daki iş merkezleri ve Şirinevler'in yoğun çarşı dokusunda restoran bacası, mutfak davlumbazı ve dükkân kliması en sık talep edilen işler."),
    ("bakirkoy", "Bakırköy", "Bakırköy'de", "Avrupa", "ofis", ["Ataköy", "Yeşilköy", "Florya", "Kartaltepe", "Zeytinlik", "Yeşilyurt"],
     "Ataköy'deki ofis ve AVM çevresi, sahil hattındaki restoranlar ve geniş daireler; klima, taze hava ve mutfak egzozu birlikte planlanıyor."),
    ("basaksehir", "Başakşehir", "Başakşehir'de", "Avrupa", "sanayi", ["İkitelli OSB", "Bahçeşehir", "Kayabaşı", "Altınşehir", "Güvercintepe", "Ziya Gökalp"],
     "İkitelli Organize Sanayi Bölgesi'nin büyük bölümü Başakşehir sınırında; atölyemize en yakın sanayi alanı olduğu için fabrika ve atölye havalandırmasında hızlı keşif planlayabiliyoruz."),
    ("bayrampasa", "Bayrampaşa", "Bayrampaşa'da", "Avrupa", "sanayi", ["Yıldırım", "Kartaltepe", "Muratpaşa", "Kocatepe", "Cevatpaşa", "Altıntepsi"],
     "Küçük sanayi siteleri ve toptancı işletmelerinde atölye havalandırması ve sac kanal işleri, apartmanlarda ise banyo-WC havalandırması öne çıkıyor."),
    ("besiktas", "Beşiktaş", "Beşiktaş'ta", "Avrupa", "ofis", ["Levent", "Etiler", "Bebek", "Ortaköy", "Arnavutköy", "Gayrettepe"],
     "Levent ve Gayrettepe'deki ofisler, Etiler ve Bebek'teki restoranlar; mutfak egzozunun komşu binaları rahatsız etmemesi ve klima dış ünitelerinin düzenli yerleşimi burada özellikle önemli."),
    ("beylikduzu", "Beylikdüzü", "Beylikdüzü'nde", "Avrupa", "sanayi", ["Yakuplu", "Kavaklı", "Adnan Kahveci", "Gürpınar", "Cumhuriyet", "Barış"],
     "Beylikdüzü Organize Sanayi ve Yakuplu'daki imalathaneler endüstriyel havalandırma isterken, site yaşamının yaygın olduğu mahallelerde otopark ve ortak alan havalandırması sık konu."),
    ("beyoglu", "Beyoğlu", "Beyoğlu'nda", "Avrupa", "ticari", ["Cihangir", "Kasımpaşa", "Gümüşsuyu", "Sütlüce", "Hasköy", "Piyalepaşa"],
     "Dar sokaklar ve tarihi yapılar arasında çok sayıda restoran ve kafe var; baca güzergâhını binaya zarar vermeden ve komşuları rahatsız etmeden çıkarmak buradaki işin temel konusu."),
    ("buyukcekmece", "Büyükçekmece", "Büyükçekmece'de", "Avrupa", "sahil", ["Mimarsinan", "Kumburgaz", "Celaliye", "Türkoba", "Pınartepe", "Karaağaç"],
     "Sahil hattındaki villalar ve yazlık evler, ana yol üzerindeki restoranlar ve iç kesimlerdeki atölyeler; nem ve tuzlu havaya karşı malzeme seçimi önemli."),
    ("catalca", "Çatalca", "Çatalca'da", "Avrupa", "sanayi", ["Ferhatpaşa", "Kaleiçi", "Binkılıç", "İzzettin", "Karacaköy"],
     "Geniş arazili depo, çiftlik ve üretim tesisleri için büyük hacimli alan havalandırması ve ısıtma; şehir merkezinden uzak olduğu için keşif gününü önceden planlıyoruz."),
    ("esenler", "Esenler", "Esenler'de", "Avrupa", "sanayi", ["Tuna", "Oruçreis", "Menderes", "Kemer", "Nine Hatun", "Fevzi Çakmak"],
     "Tekstil ve konfeksiyon atölyelerinin yoğun olduğu ilçede ütü buharı, toz ve sıcaklık tahliyesi için fan ve kanal sistemleri en çok istenen iş."),
    ("esenyurt", "Esenyurt", "Esenyurt'ta", "Avrupa", "konut", ["Ardıçlı", "Pınar", "Zafer", "Yeşilkent", "Kıraç", "Akçaburgaz"],
     "Yüksek katlı konut siteleri, kapalı otoparklar ve Akçaburgaz–Kıraç tarafındaki sanayi; otopark jet fanı, WC aspiratörü ve atölye havalandırması birlikte talep görüyor."),
    ("eyupsultan", "Eyüpsultan", "Eyüpsultan'da", "Avrupa", "konut", ["Göktürk", "Kemerburgaz", "Alibeyköy", "Rami", "Defterdar", "Akşemsettin"],
     "Göktürk ve Kemerburgaz'daki villa ve siteler ile Alibeyköy–Rami çevresindeki sanayi ve atölyeler; ilçede hem konut hem işyeri havalandırması yapılıyor."),
    ("fatih", "Fatih", "Fatih'te", "Avrupa", "ticari", ["Balat", "Aksaray", "Kumkapı", "Fındıkzade", "Şehremini", "Cerrahpaşa"],
     "Kumkapı ve Aksaray'daki restoran, otel ve lokantalar; tarihi dokudaki binalarda baca ve davlumbaz kanalını yapıya uygun güzergâhtan geçirmek dikkat istiyor."),
    ("gaziosmanpasa", "Gaziosmanpaşa", "Gaziosmanpaşa'da", "Avrupa", "konut", ["Karadeniz", "Karayolları", "Yenimahalle", "Bağlarbaşı", "Merkez", "Sarıgöl"],
     "Apartman dokusunun yoğun olduğu ilçede banyo-WC havalandırması, dükkân kliması ve küçük restoranlar için davlumbaz işleri öne çıkıyor."),
    ("gungoren", "Güngören", "Güngören'de", "Avrupa", "sanayi", ["Merter", "Tozkoparan", "Haznedar", "Gençosman", "Akıncılar", "Sanayi"],
     "Merter'in tekstil ve toptan ticaret merkezleri ile Sanayi Mahallesi'ndeki atölyeler; showroomlarda klima, üretim katlarında güçlü egzoz isteniyor."),
    ("kagithane", "Kağıthane", "Kağıthane'de", "Avrupa", "ofis", ["Seyrantepe", "Çeliktepe", "Gültepe", "Hamidiye", "Talatpaşa", "Merkez"],
     "Hızla yükselen ofis ve rezidans projeleri ile eski sanayi dokusu yan yana; ofislerde klima ve taze hava, atölyelerde egzoz ve sac kanal işi yapılıyor."),
    ("kucukcekmece", "Küçükçekmece", "Küçükçekmece'de", "Avrupa", "sanayi", ["İkitelli", "Halkalı", "Atakent", "Cennet", "Kanarya", "Tevfikbey"],
     "Atölyemiz Küçükçekmece İkitelli'de, Mehmet Akif Mahallesi'nde. Halkalı'dan Cennet'e ilçenin her noktasına kısa sürede ulaşıp keşif ve ölçü alabiliyoruz."),
    ("sariyer", "Sarıyer", "Sarıyer'de", "Avrupa", "sahil", ["Tarabya", "Yeniköy", "Emirgan", "İstinye", "Maslak", "Zekeriyaköy"],
     "Maslak'taki ofis kuleleri, Boğaz kıyısındaki restoranlar ve Zekeriyaköy villaları; ilçede klima, mutfak egzozu ve villa havalandırması birlikte yürüyor."),
    ("silivri", "Silivri", "Silivri'de", "Avrupa", "sahil", ["Selimpaşa", "Gümüşyaka", "Ortaköy", "Alibey", "Piri Mehmet Paşa", "Yeni Mahalle"],
     "Yazlık siteler, sahil restoranları ve çevredeki çiftlik-üretim tesisleri; uzak mesafe nedeniyle keşif ve montajı aynı güne toplamaya çalışıyoruz."),
    ("sultangazi", "Sultangazi", "Sultangazi'de", "Avrupa", "konut", ["Cebeci", "Esentepe", "Gazi", "Habibler", "Uğur Mumcu", "50. Yıl"],
     "Konut ağırlıklı ilçede banyo-WC aspiratörü, dükkân kliması ve küçük işletme mutfakları için davlumbaz en sık yapılan işler."),
    ("sisli", "Şişli", "Şişli'de", "Avrupa", "ofis", ["Teşvikiye", "Harbiye", "Mecidiyeköy", "Fulya", "Esentepe", "Feriköy"],
     "Mecidiyeköy–Esentepe hattındaki ofisler ve Nişantaşı çevresindeki mağaza ve restoranlar; sessiz çalışan fan ve kanal izolasyonu burada sık istenen bir detay."),
    ("zeytinburnu", "Zeytinburnu", "Zeytinburnu'nda", "Avrupa", "sanayi", ["Kazlıçeşme", "Merkezefendi", "Seyitnizam", "Beştelsiz", "Veliefendi", "Yeşiltepe"],
     "Tekstil ve deri atölyeleri, toptan satış mağazaları; üretim alanlarında toz ve buhar tahliyesi, mağazalarda klima ve taze hava dengesi kuruyoruz."),
    # Anadolu Yakası
    ("adalar", "Adalar", "Adalar'da", "Anadolu", "sahil", ["Büyükada", "Heybeliada", "Burgazada", "Kınalıada"],
     "Ahşap köşkler, oteller ve iskele çevresindeki restoranlar; malzeme ve ekipman taşıması deniz yoluyla yapıldığı için işi önceden ayrıntılı planlıyoruz."),
    ("atasehir", "Ataşehir", "Ataşehir'de", "Anadolu", "ofis", ["Atatürk", "Barbaros", "Küçükbakkalköy", "İçerenköy", "Kayışdağı", "Ferhatpaşa"],
     "Finans merkezi çevresindeki plaza ve ofisler, AVM'ler ve restoranlar; klima, taze hava ve ticari mutfak egzozu en sık konu olan işler."),
    ("beykoz", "Beykoz", "Beykoz'da", "Anadolu", "sahil", ["Kavacık", "Anadoluhisarı", "Paşabahçe", "Çubuklu", "Göksu", "Riva"],
     "Kavacık'taki ofisler, Boğaz kıyısı restoranlar ve Riva tarafındaki villalar; nemli iklim nedeniyle izolasyon ve korozyona dayanıklı malzeme öne çıkıyor."),
    ("cekmekoy", "Çekmeköy", "Çekmeköy'de", "Anadolu", "konut", ["Taşdelen", "Ömerli", "Alemdağ", "Mehmet Akif", "Merkez", "Hamidiye"],
     "Yeni konut siteleri ve müstakil evler; site otoparkları, villa mutfakları ve banyo havalandırması en çok istenen işler."),
    ("kadikoy", "Kadıköy", "Kadıköy'de", "Anadolu", "ticari", ["Moda", "Fenerbahçe", "Göztepe", "Erenköy", "Suadiye", "Bostancı"],
     "Moda ve çarşı içindeki yoğun restoran-kafe dokusu ile Bağdat Caddesi mağazaları; baca, davlumbaz ve koku tahliyesi burada en çok sorulan konu."),
    ("kartal", "Kartal", "Kartal'da", "Anadolu", "konut", ["Kordonboyu", "Yakacık", "Soğanlık", "Atalar", "Cevizli", "Topselvi"],
     "Sahil şeridindeki restoranlar, Cevizli–Soğanlık hattındaki iş yerleri ve yeni konut projeleri; otopark, mutfak ve ofis havalandırması birlikte talep görüyor."),
    ("maltepe", "Maltepe", "Maltepe'de", "Anadolu", "konut", ["Bağlarbaşı", "Altayçeşme", "İdealtepe", "Küçükyalı", "Feyzullah", "Zümrütevler"],
     "Sahil yolu üzerindeki işletmeler ve yoğun apartman dokusu; dükkân kliması, restoran bacası ve banyo-WC havalandırması sık yapılan işler."),
    ("pendik", "Pendik", "Pendik'te", "Anadolu", "sanayi", ["Kurtköy", "Kaynarca", "Çamçeşme", "Yenişehir", "Güzelyalı", "Bahçelievler"],
     "Kurtköy çevresindeki sanayi ve lojistik tesisleri endüstriyel havalandırma ve ısıtma, sahil kesimindeki restoranlar ise davlumbaz ve baca istiyor."),
    ("sancaktepe", "Sancaktepe", "Sancaktepe'de", "Anadolu", "konut", ["Sarıgazi", "Yenidoğan", "Osmangazi", "Eyüp Sultan", "Veysel Karani", "Abdurrahmangazi"],
     "Konut ağırlıklı mahallelerin yanında Samandıra tarafındaki atölyeler; ev ve dükkânlar için klima, atölyeler için egzoz fanı uyguluyoruz."),
    ("sultanbeyli", "Sultanbeyli", "Sultanbeyli'de", "Anadolu", "konut", ["Mehmet Akif", "Abdurrahmangazi", "Battalgazi", "Fatih", "Hamidiye", "Turgut Reis"],
     "Apartman ve küçük işletmelerin yoğun olduğu ilçede banyo-WC aspiratörü, lokanta davlumbazı ve dükkân kliması en sık talep."),
    ("sile", "Şile", "Şile'de", "Anadolu", "sahil", ["Balibey", "Ağva", "Hacıllı", "Çavuş"],
     "Ağva ve Şile'deki otel, pansiyon ve restoranlar ile yazlık evler; uzak mesafe nedeniyle keşif ve montajı önceden planlıyoruz."),
    ("tuzla", "Tuzla", "Tuzla'da", "Anadolu", "sanayi", ["Aydınlı", "İçmeler", "Postane", "Şifa", "Evliya Çelebi", "Mimar Sinan"],
     "Tuzla'daki organize sanayi bölgeleri ve tersane çevresindeki işletmeler; kaynak dumanı, boya buharı ve ısı tahliyesi için endüstriyel kanal ve fan sistemleri öne çıkıyor."),
    ("umraniye", "Ümraniye", "Ümraniye'de", "Anadolu", "sanayi", ["Yukarı Dudullu", "Atakent", "Çakmak", "Esenşehir", "Tantavi", "Namık Kemal"],
     "Dudullu Organize Sanayi Bölgesi'ndeki üretim tesisleri ile Tantavi–Atakent çevresindeki ofisler; ilçede hem endüstriyel hem ofis havalandırması yapılıyor."),
    ("uskudar", "Üsküdar", "Üsküdar'da", "Anadolu", "ofis", ["Kuzguncuk", "Çengelköy", "Beylerbeyi", "Altunizade", "Acıbadem", "Kısıklı"],
     "Altunizade'deki ofisler ve hastane çevresi, Boğaz kıyısındaki restoranlar ve tarihi yapılar; klima, taze hava ve mutfak egzozu birlikte planlanıyor."),
]
