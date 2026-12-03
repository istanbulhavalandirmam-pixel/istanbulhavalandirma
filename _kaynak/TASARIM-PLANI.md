# Bin-Kar Havalandırma — Tasarım Planı (2026-12-03)

## 1. Yön
- **His:** endüstriyel, sağlam, "işini sahada yapan usta firma". Kurumsal plaza havası değil.
- **Renk:** kartvizitle aynı. Siyah `#15181d` zemin, mavi `#1e6fd9` vurgu, beyaz içerik alanları. Sac/galvaniz hissi için açık gri `#f3f5f8`.
- **Yazı:** başlıklar Barlow Condensed (büyük harf, dar ve güçlü), metin Barlow.
- **Güven unsuru = gerçek iş fotoğrafı.** Stok ya da yapay zekâ görseli kullanılmayacak. Fotoğraf gelene kadar şimdiki çizimler (dönen fan, ikonlar) yer tutucu olarak kalacak.

## 2. Fotoğraf yerleri (öncelik sırasıyla)

| # | Dosya adı (`_kaynak/foto/`) | Nerede görünecek | Ne çekilmeli |
|---|---|---|---|
| 1 | `hero-ana.jpg` | Ana sayfa üst bölüm | Çatıda baca fanı ya da tavanda uzanan galvaniz kanal hattı, geniş açı |
| 2 | `atolye.jpg` | Ana sayfa "Biz kimiz", İletişim | İkitelli atölyesinin içi: sac büküm, kesilmiş kanallar |
| 3 | `usta.jpg` | Hakkımızda, ana sayfa | Ümit Bingöl iş başında (isteğe bağlı) |
| 4 | `baca-1..3.jpg` | Baca ve Davlumbaz | Restoran davlumbazı, çatıdaki baca çıkışı, baca fanı |
| 5 | `havalandirma-1..3.jpg` | Havalandırma Sistemleri | Fabrika/atölye kanal hattı, menfezler, otopark fanı |
| 6 | `sac-1..3.jpg` | Sac Kaplama | Atölyede imal edilmiş kanal parçaları, dirsekler, kaplanmış izolasyon |
| 7 | `izolasyon-1..2.jpg` | İzolasyon | Yalıtılmış kanal, üstüne sac kaplanmış hat |
| 8 | `klima-1..2.jpg` | Klima | Montajı biten iç/dış ünite, kanal tipi klima menfezi |
| 9 | `isitma-1.jpg`, `sogutma-1.jpg` | Isıtma / Soğutma | İlgili cihaz ve dağıtım kanalı |
| 10 | `once-X.jpg` / `sonra-X.jpg` | İşlerimiz sayfası | Aynı açıdan önce/sonra çiftleri (varsa) |

**İlçe sayfaları:** her ilçeye ayrı fotoğraf gerekmez. Bölge tipine göre 5 kapak fotoğrafı yeterli: sanayi, restoran/ticari, ofis, konut, sahil/villa. Belli bir ilçede yapılmış iş fotoğrafı varsa o ilçenin sayfasına ayrıca eklenebilir (örneğin `ilce-kadikoy-1.jpg`).

**Çekim notları (ustaya iletilecek):**
- Yatay çekilsin, gündüz ışığında. Telefonun ana kamerası yeterli, zoom yapılmasın.
- Müşteri tabelası, plaka ve yüz görünmesin.
- Her işten 3–5 kare: genel görünüm, yakın detay, montaj sırasında.
- Dosyalar WhatsApp'tan "belge olarak" gönderilsin. Fotoğraf olarak gönderilirse kalite düşer.

## 3. Sayfa düzenleri

### Ana sayfa (yeni sıra)
1. **Üst bölüm:** solda başlık, telefon ve WhatsApp düğmeleri; sağda `hero-ana` fotoğrafı (eğik mavi şerit korunur, fan çizimi fotoğrafın köşesine küçük rozet olur).
2. **Hizmet şeridi:** 7 hizmet, ikon + kısa ad. Yatay, kaydırılabilir.
3. **Hizmet kartları:** her karta o hizmetin fotoğrafı (kart üstü, 4:3).
4. **"Atölyeden sahaya" bölümü:** atölye fotoğrafı + kısa metin. Kanalın ölçüye göre hazırlanıp sahada monte edildiği anlatılır. ⚠ Atölye imalatı teyidi gelmeden bu bölüm yayına girmez.
5. **Son işler galerisi:** 6–8 fotoğraf, büyütmeli. "Tüm işler" düğmesi.
6. **Nasıl çalışıyoruz** (4 adım, şimdiki koyu bölüm).
7. **Hizmet bölgeleri** (ilçe listesi).
8. **SSS** ve mavi iletişim bandı.

### Hizmet sayfaları
Üst bölüm fotoğraflı → "Neler yapıyoruz" listesi + yanında 2–3 fotoğraflık mini galeri → hesaplayıcı (yalnız havalandırma sayfasında) → süreç → diğer hizmetler → SSS.

### İlçe sayfaları
Üst bölümde bölge tipinin kapak fotoğrafı → ilçe notu + mahalleler → hizmetler → (varsa) "Bu ilçede yaptığımız işler" galerisi → yakın ilçeler → SSS.

### Yeni sayfalar
- **/islerimiz/** — fotoğraf galerisi, hizmete göre filtreli (Baca · Havalandırma · Sac · Klima…). Önce/sonra çiftleri yan yana.
- **/hakkimizda/** — Ümit Bingöl, atölye, çalışma şekli. Yalnızca teyitli bilgi girer: yıl, proje sayısı ve garanti yazılmayacak.
- Menü: Ana sayfa · Hizmetler ▾ · İşlerimiz · Hizmet bölgeleri · Hakkımızda · İletişim.

## 4. Teknik
- Fotoğraflar `_kaynak/foto/` klasörüne konur. Build bunları otomatik olarak webp'ye çevirir; 480 / 800 / 1400 genişlik, `srcset` ve tembel yükleme uygulanır. Üst bölüm fotoğrafı `fetchpriority=high` ile öncelikli yüklenir.
- Bir fotoğraf yoksa o bölüm şimdiki çizimli hâliyle kalır; site hiçbir zaman kırık görünmez.
- `og-kapak.png` (1200×630): logo + "İstanbul Havalandırma" + telefon. Sitedeki fotoğraflardan biri ile üretilecek.
- Galeri büyütme: tek küçük JS dosyası, dış kütüphane yok.
- Hedef: PSI mobil 90+.

## 5. Sıra
1. Şimdi (fotoğrafsız yapılabilenler): /islerimiz/ ve /hakkimizda/ iskeleti, menü, fotoğraf yerleri ve yedek görünümler, build'e webp dönüştürme.
2. Fotoğraflar gelince: `_kaynak/foto/` klasörüne kopyala → build → kontrol.
3. Yayın: GitHub + DNS + og-kapak.

## 6. Fotoğraf dosya adları (build otomatik tanır — `_kaynak/foto/` içine koy, build çalıştır)
| Ad | Nereye düşer |
|---|---|
| `hero-ana.jpg` | Ana sayfa üst bölüm |
| `hero-<hizmet-slug>.jpg` | O hizmet/alt hizmet sayfasının üstü (ör. `hero-baca-sistemleri.jpg`) |
| `kart-<hizmet-slug>.jpg` | Hizmet kartının fotoğrafı (ana sayfa, ilçe sayfaları) |
| `<hizmet-slug>-1.jpg`, `-2`… | O hizmet sayfasının galerisi |
| `hero-profil-sanayi/ticari/ofis/konut/sahil.jpg` | O tipteki tüm ilçe sayfalarının üstü |
| `hero-ilce-<ilce>.jpg` | Tek ilçeye özel üst fotoğraf (profil fotoğrafını ezer) |
| `ilce-<ilce>-1.jpg`… | "Bu ilçede yaptığımız işler" galerisi |
| `is-01.jpg`… | İşlerimiz sayfası + ana sayfa galerisi (ilk is- fotoğrafı gelince sayfa ve menü linki otomatik açılır) |
| `atolye.jpg` / `usta.jpg` | Hakkımızda |

## 7. Kategoriler (2026-12-03 eklendi)
ughavalandirma.com menüsü + sektör taramasından 10 alt sayfa: Endüstriyel, Restoran-Mutfak, Otopark, Hücreli Fan, Menfez, Toz Toplama, Elektrostatik Filtre, Sulu Filtre (Havalandırma altında); Baca Sistemleri, Davlumbaz Sistemleri (Baca altında). Metinler genel teknik bilgi; filtre ve toz toplama işleri kartvizitte yok → Ümit Bey'e teyit ettirilecek.
