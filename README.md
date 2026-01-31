# Microsoft_Rewards

# 🤖 Gelişmiş Edge Gezinme Botu (Advanced Edge Browsing Bot)

Bu proje, **Microsoft Edge** tarayıcısını kullanarak internette "insan benzeri" gezinme simülasyonu yapan bir Python otomasyon botudur. 

Bot, Bing üzerinde otomatik aramalar yapar, web sitelerini ziyaret eder, sayfaları okur (kaydırır) ve linklere tıklar. Genellikle **Microsoft Rewards** puanı kazanmak veya web trafiği testi yapmak amacıyla kullanılır.

## 🌟 Özellikler

* **🧠 İnsan Benzeri Davranış:** Robotik hareketler yerine rastgele bekleme süreleri, yukarı-aşağı kaydırma ve okuma molaları verir.
* **🔍 Geniş Kategori Desteği:** Yemek, Haber, Finans, Spor, Teknoloji ve daha fazlası için önceden tanımlanmış yüzlerce arama terimi.
* **⚡ Bing Entegrasyonu:** Doğrudan `msedge` üzerinden Bing aramaları başlatır.
* **🖱️ Akıllı Etkileşim:** Arama sonuçlarına ve site içi linklere rastgele koordinatlar üzerinden tıklar.
* **📊 Canlı İstatistikler:** Kalan süreyi, yapılan arama sayısını ve gezilen site sayısını konsol ekranında gösterir.
* **🛡️ Fail-Safe (Güvenlik):** Fareyi ekranın köşesine götürerek programı acil durdurma özelliği.

## 📋 Gereksinimler

Bu botun çalışması için bilgisayarınızda aşağıdakilerin yüklü olması gerekir:

* **İşletim Sistemi:** Windows (Kod, `start msedge` komutunu kullanır)
* **Tarayıcı:** Microsoft Edge
* **Python:** 3.x sürümü

### Gerekli Kütüphaneler

Proje, fare ve klavye kontrolü için `pyautogui` kütüphanesini kullanır. Yüklemek için terminalde şu komutu çalıştırın:

```bash
pip install pyautogui

(Not: subprocess, time, random ve datetime Python ile yüklü gelir, ekstra kurulum gerektirmez.)

🚀 Kurulum ve Kullanım
Bu repoyu bilgisayarınıza klonlayın veya zip olarak indirin.

Terminali açın ve proje dizinine gidin.

Botu çalıştırın:

Bash

python main.py
(Dosya ismini main.py olarak kaydettiğinizi varsayıyorum)

Program başladığında sizden parametre isteyecektir (boş bırakırsanız varsayılan değerler kullanılır):

Süre: Gezinme süresi (Varsayılan: 30 dk)

Arama: Toplam arama sayısı (Varsayılan: 35)

⚠️ Önemli: Acil Durdurma (Fail-Safe)
Bu bot fare ve klavyenizin kontrolünü devralır. Eğer bot çalışırken bir sorunla karşılaşırsanız veya acilen durdurmanız gerekirse:

🛑 Fare imlecini ekranın sol üst (veya herhangi bir) köşesine hızlıca sürükleyin.

pyautogui.FAILSAFE özelliği devreye girecek ve program güvenli bir şekilde sonlandırılacaktır.

⚙️ Özelleştirme
Kod içerisindeki GelismisGezinmeBotu sınıfında bulunan listeleri düzenleyerek botu kendi ihtiyaçlarınıza göre ayarlayabilirsiniz:

Arama Terimleri: self.aramalar sözlüğüne yeni kategoriler ekleyebilirsiniz.

Hedef Siteler: self.siteler listesine ziyaret edilmesini istediğiniz URL'leri ekleyebilirsiniz.

📝 Çalışma Mantığı
Başlangıç: Kullanıcıdan hedef süre ve arama sayısını alır.

Döngü:

Rastgele bir işlem seçer (Arama yapma veya Site gezme).

Arama: Bing'i açar -> Terim aratır -> Sonuçlara tıklar -> Sayfada gezinir.

Site Gezme: Favori sitelerden birini açar -> Haber okur -> Linklere tıklar.

Bekleme: İşlemler arasında "kahve molası" tadında rastgele süreler bekler.

Bitiş: Hedeflenen süre veya işlem sayısı dolduğunda rapor sunar.

⚖️ Yasal Uyarı (Disclaimer)
Bu yazılım sadece eğitim ve test amaçlıdır. Otomasyon araçlarının web sitelerinde kullanımı, ilgili platformların (Microsoft Rewards vb.) hizmet koşullarına aykırı olabilir. Bu aracın kullanımından doğabilecek hesap yasaklanmaları veya diğer sorunlardan kullanıcı sorumludur.
