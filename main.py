import subprocess
import pyautogui
import time
import random
from datetime import datetime, timedelta


class GelismisGezinmeBotu:
    def __init__(self):
        # Arama terimleri - Kategorilere göre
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

        # Gezinilecek siteler - Kategorilere göre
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
                "https://yemek.com/tarif-ara",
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
        pyautogui.PAUSE = 0.1
        self.baslangic_zamani = None
        self.hedef_sure = 30

    def edge_ile_ac(self, url):
        """Edge ile URL aç"""
        subprocess.Popen(['start', 'msedge', url], shell=True)

    def bekle(self, min_sure=1, max_sure=3):
        """Rastgele süre bekle"""
        time.sleep(random.uniform(min_sure, max_sure))

    def sayfa_yuklensin(self):
        """Sayfanın yüklenmesini bekle"""
        self.bekle(3, 5)

    def asagi_kaydir(self, miktar=None):
        """Sayfayı aşağı kaydır"""
        if miktar is None:
            miktar = random.randint(-5, -2)
        pyautogui.scroll(miktar)
        self.bekle(0.5, 1.5)

    def yukari_kaydir(self):
        """Sayfayı yukarı kaydır"""
        pyautogui.scroll(random.randint(1, 3))
        self.bekle(0.5, 1)

    def oku_ve_gezin(self):
        """Sayfada okuyormuş gibi gezin"""
        # Yavaş yavaş aşağı kaydır (okuyormuş gibi)
        okuma_suresi = random.randint(3, 6)
        for _ in range(okuma_suresi):
            self.asagi_kaydir(random.randint(-2, -1))
            self.bekle(1, 3)  # Okuma süresi

            # Bazen dur ve "oku"
            if random.random() < 0.3:
                self.bekle(2, 4)

        # Bazen yukarı kaydır (tekrar bak)
        if random.random() < 0.4:
            self.yukari_kaydir()
            self.bekle(1, 2)

    def linke_tikla_arama_sonucu(self):
        """Arama sonuçlarından bir linke tıkla"""
        # Bing arama sonuçları genellikle bu alanda
        # İlk 5 sonuçtan birine tıkla
        sonuc_pozisyonlari = [
            (random.randint(300, 700), random.randint(280, 350)),  # 1. sonuç
            (random.randint(300, 700), random.randint(400, 470)),  # 2. sonuç
            (random.randint(300, 700), random.randint(520, 590)),  # 3. sonuç
            (random.randint(300, 700), random.randint(640, 710)),  # 4. sonuç
        ]

        # Rastgele bir sonuç seç (üsttekiler daha olası)
        agirliklar = [0.4, 0.3, 0.2, 0.1]
        secim = random.choices(sonuc_pozisyonlari, weights=agirliklar, k=1)[0]

        x, y = secim
        pyautogui.click(x, y)

    def linke_tikla_sayfa_ici(self):
        """Sayfa içindeki rastgele bir linke tıkla"""
        # Sayfa ortasına yakın bir yere tıkla
        x = random.randint(200, 1000)
        y = random.randint(300, 550)
        pyautogui.click(x, y)

    def geri_don(self):
        """Önceki sayfaya dön"""
        pyautogui.hotkey('alt', 'left')
        self.bekle(1, 2)

    def sekme_kapat(self):
        """Sekmeyi kapat"""
        pyautogui.hotkey('ctrl', 'w')
        self.bekle(0.3, 0.6)

    def kalan_sure(self):
        """Kalan süreyi saniye olarak döndür"""
        if not self.baslangic_zamani:
            return 0
        gecen = datetime.now() - self.baslangic_zamani
        kalan = timedelta(minutes=self.hedef_sure) - gecen
        return max(0, kalan.total_seconds())

    def sure_formatla(self):
        """Kalan süreyi MM:SS formatında döndür"""
        kalan = self.kalan_sure()
        dakika = int(kalan // 60)
        saniye = int(kalan % 60)
        return f"{dakika:02d}:{saniye:02d}"

    def arama_yap_ve_gezin(self):
        """Arama yap, sonuçlara tıkla, sitelerde gezin"""
        # Rastgele kategori ve terim seç
        kategori = random.choice(list(self.aramalar.keys()))
        terim = random.choice(self.aramalar[kategori])

        print(f"\n   📂 Kategori: {kategori.upper()}")
        print(f"   🔍 Aranıyor: {terim}")

        # 1. Bing'de ara
        url = f"https://www.bing.com/search?q={terim.replace(' ', '+')}"
        self.edge_ile_ac(url)
        self.sayfa_yuklensin()

        # 2. Arama sonuçlarını incele
        print(f"   📜 Sonuçlar inceleniyor...")
        self.asagi_kaydir()
        self.bekle(1, 2)
        self.asagi_kaydir()
        self.bekle(1, 2)

        # 3. Bir sonuca tıkla
        print(f"   🖱️ Bir sonuca tıklanıyor...")
        self.linke_tikla_arama_sonucu()
        self.sayfa_yuklensin()

        # 4. Açılan sitede gezin
        print(f"   🌐 Site okunuyor ve geziliyor...")
        self.oku_ve_gezin()

        # 5. Sitede başka bir linke tıkla (%50 ihtimal)
        if random.random() < 0.5:
            print(f"   🔗 Sitede başka bir sayfaya geçiliyor...")
            self.linke_tikla_sayfa_ici()
            self.sayfa_yuklensin()
            self.oku_ve_gezin()

            # Bazen bir link daha (%30 ihtimal)
            if random.random() < 0.3:
                print(f"   🔗 Bir sayfa daha geziliyor...")
                self.linke_tikla_sayfa_ici()
                self.sayfa_yuklensin()
                self.oku_ve_gezin()

        # 6. Sekmeyi kapat
        print(f"   ✅ Arama tamamlandı!")
        self.sekme_kapat()

    def site_ziyaret_et(self):
        """Rastgele bir siteyi ziyaret et ve gez"""
        # Rastgele kategori ve site seç
        kategori = random.choice(list(self.siteler.keys()))
        site = random.choice(self.siteler[kategori])
        site_adi = site.split("//")[1].split("/")[0]

        print(f"\n   📂 Kategori: {kategori.upper()}")
        print(f"   🌐 Ziyaret ediliyor: {site_adi}")

        # 1. Siteyi aç
        self.edge_ile_ac(site)
        self.sayfa_yuklensin()

        # 2. Ana sayfada gezin
        print(f"   📜 Ana sayfa geziliyor...")
        self.oku_ve_gezin()

        # 3. Bir habere/içeriğe tıkla (%70 ihtimal)
        if random.random() < 0.7:
            print(f"   🖱️ Bir içeriğe tıklanıyor...")
            self.linke_tikla_sayfa_ici()
            self.sayfa_yuklensin()

            # 4. İçeriği oku
            print(f"   📖 İçerik okunuyor...")
            self.oku_ve_gezin()

            # 5. Başka bir içeriğe geç (%40 ihtimal)
            if random.random() < 0.4:
                print(f"   🔗 Başka bir içeriğe geçiliyor...")

                # Ya yeni linke tıkla ya da geri dön
                if random.random() < 0.5:
                    self.linke_tikla_sayfa_ici()
                else:
                    self.geri_don()

                self.sayfa_yuklensin()
                self.oku_ve_gezin()

                # Bir içerik daha (%30 ihtimal)
                if random.random() < 0.3:
                    print(f"   🔗 Bir içerik daha...")
                    self.linke_tikla_sayfa_ici()
                    self.sayfa_yuklensin()
                    self.oku_ve_gezin()

        # 6. Sekmeyi kapat
        print(f"   ✅ Site gezisi tamamlandı!")
        self.sekme_kapat()

    def calistir(self, sure_dakika=30, arama_sayisi=35):
        """Ana çalıştırma fonksiyonu"""
        self.hedef_sure = sure_dakika
        self.baslangic_zamani = datetime.now()

        print("\n" + "=" * 60)
        print("🚀 GELİŞMİŞ EDGE GEZİNME BOTU v2.0")
        print("=" * 60)
        print(f"   ⏱️  Hedef Süre      : {sure_dakika} dakika")
        print(f"   🔍 Hedef Arama     : {arama_sayisi} adet")
        print(f"   🌐 Tarayıcı        : Microsoft Edge")
        print(f"   📂 Kategori Sayısı : {len(self.aramalar)}")
        print("=" * 60)
        print("   ⚠️  Durdurmak için fareyi ekranın köşesine götür!")
        print("=" * 60)

        print("\n⏳ 5 saniye içinde başlıyor...")
        for i in range(5, 0, -1):
            print(f"   {i}...")
            time.sleep(1)
        print("   🚀 BAŞLADI!\n")

        # İstatistikler
        arama_yapildi = 0
        site_gezildi = 0
        toplam_islem = 0

        while self.kalan_sure() > 0:
            toplam_islem += 1
            kalan = self.sure_formatla()

            print(f"\n{'=' * 60}")
            print(f"⏱️  KALAN SÜRE: {kalan} | İşlem #{toplam_islem}")
            print(f"📊 Aramalar: {arama_yapildi}/{arama_sayisi} | Site Gezileri: {site_gezildi}")
            print("=" * 60)

            # Karar: Arama mı, site gezisi mi?
            if arama_yapildi < arama_sayisi:
                # Öncelikle aramaları tamamla
                if random.random() < 0.65:
                    arama_yapildi += 1
                    self.arama_yap_ve_gezin()
                else:
                    site_gezildi += 1
                    self.site_ziyaret_et()
            else:
                # Aramalar bitti, sadece site gez
                site_gezildi += 1
                self.site_ziyaret_et()

            # İşlemler arası bekleme
            if self.kalan_sure() > 0:
                bekleme = random.uniform(8, 20)
                print(f"\n   ☕ Sonraki işlem için {bekleme:.0f} saniye bekleniyor...")
                time.sleep(bekleme)

        # Final özeti
        toplam_dakika = (datetime.now() - self.baslangic_zamani).total_seconds() / 60

        print("\n" + "=" * 60)
        print("🎉 GEZİNME TAMAMLANDI!")
        print("=" * 60)
        print(f"   ⏱️  Toplam Süre     : {toplam_dakika:.1f} dakika")
        print(f"   🔍 Yapılan Arama   : {arama_yapildi}")
        print(f"   🌐 Gezilen Site    : {site_gezildi}")
        print(f"   📊 Toplam İşlem    : {toplam_islem}")
        print("=" * 60)
        print("   💰 Puanlarınızı kontrol edin:")
        print("   🔗 https://rewards.microsoft.com")
        print("=" * 60)


# Ana program
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("🌐 MICROSOFT EDGE - GELİŞMİŞ GEZİNME BOTU v2.0")
    print("=" * 60)
    print("   Bu bot Edge tarayıcısında:")
    print("   • Bing'de arama yapar")
    print("   • Arama sonuçlarına tıklar")
    print("   • Sitelerde gezinir ve okur")
    print("   • Linklere tıklayarak sayfa değiştirir")
    print("=" * 60)

    bot = GelismisGezinmeBotu()

    try:
        print("\n📋 AYARLAR:")
        sure = input("   ⏱️  Kaç dakika gezinilsin? (varsayılan: 30): ").strip()
        sure = int(sure) if sure else 30

        arama = input("   🔍 Kaç arama yapılsın? (varsayılan: 35): ").strip()
        arama = int(arama) if arama else 35

    except ValueError:
        sure = 30
        arama = 35

    try:
        bot.calistir(sure_dakika=sure, arama_sayisi=arama)

    except KeyboardInterrupt:
        print("\n\n⚠️ Kullanıcı tarafından durduruldu (Ctrl+C)")

    except pyautogui.FailSafeException:
        print("\n\n⚠️ Güvenlik durdurması! (Fare köşeye götürüldü)")

    except Exception as e:
        print(f"\n\n❌ Beklenmeyen hata: {e}")

    print("\n👋 Program sonlandı. İyi günler!")