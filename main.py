import subprocess
import pyautogui
import pyperclip
import time
import random
from datetime import datetime, timedelta


class GelismisGezinmeBotu:
    def __init__(self):
        self.aramalar = {
            "yemek": [
                "yemek tarifleri", "kolay yemek tarifleri", "pratik yemekler",
                "akşam yemeği tarifleri", "çorba tarifleri", "salata tarifleri",
                "tatlı tarifleri", "kek tarifi", "börek tarifi", "makarna tarifi",
                "pilav çeşitleri", "et yemekleri", "tavuk yemekleri",
                "vejetaryen tarifler", "diyet yemekleri", "kahvaltı tarifleri"
            ],
            "haber": [
                "son dakika haberleri", "gündem haberleri", "dünya haberleri",
                "ekonomi haberleri", "spor haberleri", "magazin haberleri",
                "teknoloji haberleri", "sağlık haberleri", "eğitim haberleri"
            ],
            "finans": [
                "dolar kuru", "euro kuru", "altın fiyatı", "gümüş fiyatı",
                "borsa istanbul", "bitcoin fiyatı", "döviz kurları",
                "faiz oranları", "enflasyon oranı", "benzin fiyatı"
            ],
            "spor": [
                "süper lig puan durumu", "şampiyonlar ligi", "maç sonuçları",
                "transfer haberleri", "galatasaray haberleri", "fenerbahçe haberleri",
                "beşiktaş haberleri", "NBA sonuçları", "F1 yarış sonuçları"
            ],
            "teknoloji": [
                "yeni çıkan telefonlar", "laptop önerileri", "tablet önerileri",
                "oyun haberleri", "yazılım haberleri", "yapay zeka haberleri",
                "siber güvenlik", "elektrikli arabalar", "uzay haberleri"
            ],
            "eglence": [
                "netflix yeni diziler", "yeni filmler 2024", "vizyondaki filmler",
                "dizi önerileri", "film önerileri", "kitap önerileri",
                "müzik listeleri", "konser takvimi", "tiyatro oyunları"
            ],
            "saglik": [
                "sağlıklı beslenme", "diyet listesi", "egzersiz programı",
                "vitamin eksikliği belirtileri", "uyku düzeni", "stres yönetimi",
                "bağışıklık güçlendirme", "doğal tedavi yöntemleri"
            ],
            "seyahat": [
                "tatil yerleri türkiye", "ucuz tatil", "otel fiyatları",
                "uçak bileti", "gezi rehberi", "kamp yerleri",
                "yurt dışı tatil", "vize işlemleri", "pasaport yenileme"
            ],
            "genel": [
                "hava durumu", "istanbul hava durumu", "trafik durumu",
                "nöbetçi eczane", "bugün tatil mi", "piyango sonuçları",
                "deprem haberleri", "seçim anketi", "asgari ücret 2024"
            ]
        }

        self.siteler = {
            "haber": [
                "https://www.hurriyet.com.tr",
                "https://www.milliyet.com.tr",
                "https://www.sabah.com.tr",
                "https://www.haberturk.com",
                "https://www.ntv.com.tr",
                "https://www.sozcu.com.tr",
                "https://www.cnnturk.com"
            ],
            "spor": [
                "https://www.fanatik.com.tr",
                "https://www.sporx.com",
                "https://www.mackolik.com",
                "https://www.fotomac.com.tr"
            ],
            "teknoloji": [
                "https://www.donanimhaber.com",
                "https://www.technopat.net",
                "https://www.webtekno.com",
                "https://www.shiftdelete.net",
                "https://www.chip.com.tr"
            ],
            "yemek": [
                "https://www.nefisyemektarifleri.com",
                "https://www.yemek.com",
                "https://www.lezzet.com.tr"
            ],
            "alisveris": [
                "https://www.hepsiburada.com",
                "https://www.trendyol.com",
                "https://www.n11.com",
                "https://www.amazon.com.tr"
            ],
            "finans": [
                "https://www.bloomberght.com",
                "https://www.doviz.com",
                "https://www.investing.com/tr",
                "https://bigpara.hurriyet.com.tr"
            ],
            "genel": [
                "https://www.msn.com/tr-tr",
                "https://tr.wikipedia.org/wiki/Anasayfa",
                "https://www.onedio.com",
                "https://eksisozluk.com"
            ]
        }

        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.15
        self.baslangic_zamani = None
        self.hedef_sure = 30

        # Ekran boyutunu al
        self.ekran_genislik, self.ekran_yukseklik = pyautogui.size()
        print(f"   🖥️  Ekran: {self.ekran_genislik}x{self.ekran_yukseklik}")

    # ──────────────────────────────────────────────
    # TEMEL YARDIMCI FONKSİYONLAR
    # ──────────────────────────────────────────────

    def bekle(self, min_sure=1.0, max_sure=3.0):
        time.sleep(random.uniform(min_sure, max_sure))

    def yeni_sekme_ac(self, url):
        """
        Ctrl+T ile yeni sekme aç, adres çubuğuna URL yapıştır ve Enter'a bas.
        subprocess yerine bu yöntem çok daha güvenilir çalışır.
        """
        try:
            # Yeni sekme
            pyautogui.hotkey('ctrl', 't')
            self.bekle(1.2, 2.0)

            # Adres çubuğuna odaklan
            pyautogui.hotkey('ctrl', 'l')
            self.bekle(0.5, 0.8)

            # Panoyu kullanarak URL yaz (Türkçe karakter sorunu olmaz)
            pyperclip.copy(url)
            pyautogui.hotkey('ctrl', 'v')
            self.bekle(0.3, 0.5)
            pyautogui.press('enter')

        except Exception as e:
            print(f"   ⚠️  Sekme açma hatası: {e}")

    def edge_baslat(self):
        """Edge'i ilk kez başlat (program açılışında bir kez çağrılır)."""
        subprocess.Popen(['start', 'msedge', 'https://www.bing.com'], shell=True)
        time.sleep(4)  # Edge'in açılmasını bekle

    def sayfa_yuklensin(self, min_s=3.5, max_s=6.0):
        """Sayfanın yüklenmesi için bekle."""
        time.sleep(random.uniform(min_s, max_s))

    def asagi_kaydir(self, adim=None):
        adim = adim or random.randint(3, 6)
        for _ in range(adim):
            pyautogui.scroll(-3)
            self.bekle(0.15, 0.4)

    def yukari_kaydir(self, adim=None):
        adim = adim or random.randint(2, 4)
        for _ in range(adim):
            pyautogui.scroll(3)
            self.bekle(0.15, 0.3)

    def oku_ve_gezin(self):
        """Sayfada okuyormuş gibi yukarı-aşağı gezin."""
        tur_sayisi = random.randint(2, 5)
        for _ in range(tur_sayisi):
            self.asagi_kaydir(random.randint(2, 4))
            self.bekle(1.5, 3.5)
            if random.random() < 0.25:
                self.bekle(2.0, 4.0)   # "okuma molası"
        if random.random() < 0.35:
            self.yukari_kaydir()
            self.bekle(1.0, 2.0)

    def geri_don(self):
        pyautogui.hotkey('alt', 'left')
        self.bekle(1.5, 2.5)

    def sekme_kapat(self):
        pyautogui.hotkey('ctrl', 'w')
        self.bekle(0.5, 1.0)

    # ──────────────────────────────────────────────
    # BING ARAMA FONKSİYONU (GÜVENİLİR YOL)
    # ──────────────────────────────────────────────

    def bing_arama_yap(self, terim):
        """
        Adres çubuğuna URL yapıştırarak Bing araması yap.
        Koordinata tıklamak yerine URL doğrudan kullanılır → istikrarlı.
        """
        url = "https://www.bing.com/search?q=" + terim.replace(" ", "+")
        self.yeni_sekme_ac(url)
        self.sayfa_yuklensin(4.0, 7.0)

    # ──────────────────────────────────────────────
    # ARAMA SONUÇLARINA TIKLA
    # ──────────────────────────────────────────────

    def arama_sonucuna_tikla(self):
        """
        Bing sonuç sayfasında Tab tuşuyla linklere odaklan,
        Enter ile aç. Koordinat bağımlılığını ortadan kaldırır.
        """
        try:
            # Sayfanın içine odaklan
            merkez_x = self.ekran_genislik // 2
            merkez_y = self.ekran_yukseklik // 2
            pyautogui.click(merkez_x, merkez_y)
            self.bekle(0.5, 1.0)

            # İlk arama sonucuna ulaşmak için birkaç Tab
            tab_sayisi = random.randint(3, 7)
            for _ in range(tab_sayisi):
                pyautogui.press('tab')
                self.bekle(0.1, 0.2)

            pyautogui.press('enter')
            self.sayfa_yuklensin(3.5, 6.5)
            return True

        except Exception as e:
            print(f"   ⚠️  Sonuca tıklama hatası: {e}")
            return False

    # ──────────────────────────────────────────────
    # SAYFA İÇİ LİNKE TIKLA
    # ──────────────────────────────────────────────

    def sayfa_ici_link_tikla(self):
        """
        Sayfa içindeki rastgele bir linke Tab+Enter ile tıkla.
        Koordinat kullanılmaz → çözünürlükten bağımsız.
        """
        try:
            # Sayfaya odaklan
            merkez_x = self.ekran_genislik // 2
            merkez_y = int(self.ekran_yukseklik * 0.4)
            pyautogui.click(merkez_x, merkez_y)
            self.bekle(0.4, 0.8)

            tab_sayisi = random.randint(2, 8)
            for _ in range(tab_sayisi):
                pyautogui.press('tab')
                self.bekle(0.1, 0.2)

            pyautogui.press('enter')
            self.sayfa_yuklensin(3.0, 6.0)
            return True

        except Exception as e:
            print(f"   ⚠️  Sayfa içi link hatası: {e}")
            return False

    # ──────────────────────────────────────────────
    # ZAMAN HESAPLAMA
    # ──────────────────────────────────────────────

    def kalan_sure(self):
        if not self.baslangic_zamani:
            return 0
        gecen = datetime.now() - self.baslangic_zamani
        kalan = timedelta(minutes=self.hedef_sure) - gecen
        return max(0, kalan.total_seconds())

    def sure_formatla(self):
        kalan = self.kalan_sure()
        return f"{int(kalan // 60):02d}:{int(kalan % 60):02d}"

    # ──────────────────────────────────────────────
    # ANA İŞ AKIŞLARI
    # ──────────────────────────────────────────────

    def arama_yap_ve_gezin(self):
        """Bing'de ara → sonuca gir → siteyi gez → sekmeyi kapat."""
        kategori = random.choice(list(self.aramalar.keys()))
        terim    = random.choice(self.aramalar[kategori])

        print(f"\n   📂 Kategori : {kategori.upper()}")
        print(f"   🔍 Aranıyor : {terim}")

        # 1. Ara
        self.bing_arama_yap(terim)

        # 2. Sonuçları kısaca incele
        print("   📜 Sonuçlar inceleniyor...")
        self.asagi_kaydir(random.randint(2, 3))
        self.bekle(1.0, 2.0)

        # 3. Bir sonuca tıkla
        print("   🖱️  Bir sonuca giriliyor...")
        basarili = self.arama_sonucuna_tikla()

        if not basarili:
            print("   ⚠️  Sonuca girilemedi, sekme kapatılıyor.")
            self.sekme_kapat()
            return

        # 4. Sitede oku
        print("   🌐 Site okunuyor...")
        self.oku_ve_gezin()

        # 5. Sitede ilave gezinti (%50)
        if random.random() < 0.50:
            print("   🔗 Sitede başka sayfaya geçiliyor...")
            self.sayfa_ici_link_tikla()
            self.oku_ve_gezin()

            if random.random() < 0.30:
                print("   🔗 Bir sayfa daha...")
                self.sayfa_ici_link_tikla()
                self.oku_ve_gezin()

        print("   ✅ Arama tamamlandı!")
        self.sekme_kapat()

    def site_ziyaret_et(self):
        """Doğrudan bir siteye git → içerik oku → linkle gez → kapat."""
        kategori = random.choice(list(self.siteler.keys()))
        site     = random.choice(self.siteler[kategori])
        site_adi = site.split("//")[1].split("/")[0]

        print(f"\n   📂 Kategori : {kategori.upper()}")
        print(f"   🌐 Ziyaret  : {site_adi}")

        self.yeni_sekme_ac(site)
        self.sayfa_yuklensin(4.0, 7.0)

        print("   📜 Ana sayfa geziliyor...")
        self.oku_ve_gezin()

        if random.random() < 0.70:
            print("   🖱️  İçeriğe giriliyor...")
            if self.sayfa_ici_link_tikla():
                print("   📖 İçerik okunuyor...")
                self.oku_ve_gezin()

                if random.random() < 0.40:
                    print("   🔗 Başka içeriğe geçiliyor...")
                    if random.random() < 0.50:
                        self.sayfa_ici_link_tikla()
                    else:
                        self.geri_don()
                    self.oku_ve_gezin()

                    if random.random() < 0.30:
                        print("   🔗 Bir içerik daha...")
                        self.sayfa_ici_link_tikla()
                        self.oku_ve_gezin()

        print("   ✅ Site gezisi tamamlandı!")
        self.sekme_kapat()

    # ──────────────────────────────────────────────
    # ÇALIŞTIR
    # ──────────────────────────────────────────────

    def calistir(self, sure_dakika=30, arama_sayisi=35):
        self.hedef_sure = sure_dakika
        self.baslangic_zamani = datetime.now()

        print("\n" + "=" * 60)
        print("🚀 GELİŞMİŞ EDGE GEZİNME BOTU v3.0")
        print("=" * 60)
        print(f"   ⏱️  Hedef Süre : {sure_dakika} dakika")
        print(f"   🔍 Hedef Arama: {arama_sayisi} adet")
        print(f"   🌐 Tarayıcı   : Microsoft Edge")
        print("=" * 60)
        print("   ⚠️  Durdurmak için fareyi ekranın köşesine götür!")
        print("=" * 60)

        # Edge'i başlat (ilk açılış)
        print("\n   🌐 Edge başlatılıyor...")
        self.edge_baslat()

        print("\n⏳ 5 saniye içinde başlıyor...")
        for i in range(5, 0, -1):
            print(f"   {i}...")
            time.sleep(1)
        print("   🚀 BAŞLADI!\n")

        arama_yapildi = 0
        site_gezildi  = 0
        toplam_islem  = 0

        while self.kalan_sure() > 0:
            toplam_islem += 1
            kalan = self.sure_formatla()

            print(f"\n{'=' * 60}")
            print(f"⏱️  KALAN: {kalan} | İşlem #{toplam_islem}")
            print(f"📊 Aramalar: {arama_yapildi}/{arama_sayisi} | Siteler: {site_gezildi}")
            print("=" * 60)

            try:
                if arama_yapildi < arama_sayisi and random.random() < 0.65:
                    arama_yapildi += 1
                    self.arama_yap_ve_gezin()
                else:
                    site_gezildi += 1
                    self.site_ziyaret_et()

            except pyautogui.FailSafeException:
                raise  # Güvenlik durdurması → üstte yakalanacak

            except Exception as e:
                print(f"   ❌ İşlem hatası (atlanıyor): {e}")
                # Açık sekme varsa kapat, devam et
                try:
                    self.sekme_kapat()
                except Exception:
                    pass

            if self.kalan_sure() > 0:
                bekleme = random.uniform(8, 20)
                print(f"\n   ☕ {bekleme:.0f} sn bekleniyor...")
                time.sleep(bekleme)

        # Özet
        toplam_dakika = (datetime.now() - self.baslangic_zamani).total_seconds() / 60
        print("\n" + "=" * 60)
        print("🎉 GEZİNME TAMAMLANDI!")
        print("=" * 60)
        print(f"   ⏱️  Toplam Süre : {toplam_dakika:.1f} dakika")
        print(f"   🔍 Aramalar    : {arama_yapildi}")
        print(f"   🌐 Siteler     : {site_gezildi}")
        print(f"   📊 İşlemler    : {toplam_islem}")
        print("=" * 60)
        print("   💰 https://rewards.microsoft.com")
        print("=" * 60)


# ──────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("🌐 MICROSOFT EDGE — GELİŞMİŞ GEZİNME BOTU v3.0")
    print("=" * 60)
    print("   Gerekli paket: pip install pyperclip")
    print("=" * 60)

    bot = GelismisGezinmeBotu()

    try:
        sure  = input("\n   ⏱️  Kaç dakika? (varsayılan 30): ").strip()
        arama = input("   🔍 Kaç arama?  (varsayılan 35): ").strip()
        sure  = int(sure)  if sure  else 30
        arama = int(arama) if arama else 35
    except ValueError:
        sure, arama = 30, 35

    try:
        bot.calistir(sure_dakika=sure, arama_sayisi=arama)
    except KeyboardInterrupt:
        print("\n\n⚠️  Kullanıcı durdurdu (Ctrl+C)")
    except pyautogui.FailSafeException:
        print("\n\n⚠️  Güvenlik durdurması! (Fare köşeye götürüldü)")
    except Exception as e:
        print(f"\n\n❌ Beklenmeyen hata: {e}")

    print("\n👋 İyi günler!")