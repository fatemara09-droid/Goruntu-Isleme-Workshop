# 📷 Görüntü İşleme Workshop Projesi

## 📌 Proje Hakkında

Bu proje, İYC Tech Workshop Series kapsamında Python ve OpenCV kullanılarak hazırlanmıştır.

Workshop süresince görüntü işleme tekniklerini öğrenmek, teorik bilgileri uygulamaya aktarmak ve farklı görüntü/video işleme uygulamaları geliştirmek amacıyla çalışmalar gerçekleştirilmiştir.

Proje kapsamında temel görüntü işlemeden başlayarak ileri seviye görüntü analizi, nesne tespiti, nesne takibi, YOLOv8 ve trafik analizi gibi konular üzerinde çalışılmıştır.

## 🛠️ Kullanılan Teknolojiler

- Python 3
- OpenCV
- NumPy
- Matplotlib
- YOLOv8

---

## Ders 01 – Python ve OpenCV'ye Giriş

### Bu Derste Neler Yaptık?

- Python ve OpenCV çalışma ortamını hazırladık.
- Gerekli kütüphaneleri yükledik ve sürümlerini kontrol ettik.
- OpenCV kullanarak bilgisayardan görüntü okumayı öğrendik.
- Görüntüleri ekranda göstermeyi ve kaydetmeyi uyguladık.
- Video dosyasını açmayı ve video üzerinde işlem yapmayı denedik.
- Kamera üzerinden canlı görüntü almayı öğrendik.
- Basit bir test görüntüsü oluşturarak OpenCV'nin doğru çalıştığını kontrol ettik.

### Kullanılan Dosyalar

- `test_opencv.py`
- `resim_video_kamera.py`

---

## Ders 02 – ROI, Görüntü Döndürme ve Dijital Zoom

### Bu Derste Neler Yaptık?

- Görüntü üzerinde belirli bir bölgeyi (ROI – Region of Interest) seçtik.
- Seçilen bölgeyi kırparak ayrı bir görüntü elde ettik.
- Görüntüyü farklı açılarda döndürdük.
- Dijital zoom işlemi uygulayarak görüntüyü yakınlaştırdık.
- Görüntü üzerinde bulanıklaştırma işlemi gerçekleştirdik.
- Yapılan işlemlerin sonuçlarını karşılaştırdık.

### Kullanılan Dosya

- `roi_rotation_zoom.py`

### Görsel Sonuç

![ROI, Döndürme ve Zoom Sonucu](Ders-02/roi_dondurme_zoom_sonuclari.png)

---

## Ders 03 – Canlı Filigran ve Görüntü Aritmetiği

### Bu Derste Neler Yaptık?

- Görüntü üzerine filigran (Watermark) ekledik.
- NumPy kullanarak görüntü aritmetiği işlemlerini inceledik.
- NumPy toplama işlemi ile OpenCV `cv2.add()` fonksiyonu arasındaki farkı öğrendik.
- Görüntünün parlaklığını değiştirdik.
- Filigranın şeffaflığını ayarladık.
- Kamera veya video üzerinde canlı filigran uygulaması yaptık.
- İşlenen görüntüyü kaydetmeyi öğrendik.

### Kullanılan Dosya

- `canli_filigran.py`

---

## Ders 04 – Video İşleme ve Kenar Tespiti

### Bu Derste Neler Yaptık?

- Video dosyasını OpenCV ile açtık.
- Video karelerini tek tek işledik.
- Görüntüyü gri tonlamaya dönüştürdük.
- Gaussian Blur kullanarak görüntüdeki gürültüyü azalttık.
- Canny algoritması ile görüntüdeki kenarları tespit ettik.
- Tespit edilen kenarları görüntü üzerinde gösterdik.
- İşlenmiş video karelerini yeni bir video dosyasına kaydettik.

### Kullanılan Dosya

- `video_kenar_kayit.py`

---

## Ders 05 – Gri Tonlama (Grayscale)

### Bu Derste Neler Yaptık?

- Renkli görüntüyü OpenCV ile okuduk.
- Görüntüyü gri tonlamaya dönüştürdük.
- Renkli ve gri görüntü arasındaki farkı inceledik.
- Dönüştürülen görüntüyü bilgisayara kaydettik.
- Gri tonlamanın görüntü işlemedeki önemini öğrendik.

### Kullanılan Dosya

- `grayscale.py`

### Görsel Sonuç

![Renkli ve Gri Görüntü Karşılaştırması](Ders-05/orijinal_geri_karsilastirma.png)

---

## Ders 06 – Histogram Analizi ve Görüntü Teşhisi

### Bu Derste Neler Yaptık?

- OpenCV kullanarak görüntü histogramı oluşturduk.
- `cv2.calcHist()` fonksiyonu ile piksel değerlerinin dağılımını analiz ettik.
- `cv2.normalize()` kullanarak histogram değerlerini ölçeklendirdik.
- Görüntülerin ortalama parlaklık ve standart sapma değerlerini hesapladık.
- Görüntüleri karanlık, düşük kontrastlı, normal ve parlak olarak sınıflandırdık.
- Farklı özelliklere sahip örnek görüntüler oluşturarak histogramları karşılaştırdık.

### Kullanılan Dosya

- `histogram_analizi.py`

### Görsel Sonuç

![Histogram Analizi Sonucu](Ders-06/histogram_analizi_sonucu.png)

---

## Ders 07 – Görüntü İyileştirme

### Bu Derste Neler Yaptık?

- Görüntü kontrastını artırmak için germe işlemi uyguladık.
- Histogram eşitleme yöntemi ile görüntüleri iyileştirdik.
- CLAHE yöntemi ile yerel kontrastı artırdık.
- Renkli görüntüler üzerinde LAB renk uzayını kullandık.
- Farklı görüntü iyileştirme yöntemlerinin sonuçlarını karşılaştırdık.

### Kullanılan Dosya

- `goruntu_iyilestirme.py`

### Görsel Sonuçlar

**Deney A – Düşük Kontrast**

![Deney A - Düşük Kontrast](Ders-07/deney_A_dusuk_kontrast.png)

**Deney B – Dengesiz Işık**

![Deney B - Dengesiz Işık](Ders-07/deney_B_dengesiz_isik.png)

**Deney C – Renkli Görüntü Karşılaştırması**

![Deney C - Renkli Görüntü Karşılaştırması](Ders-07/deney_c_renkli_karsilastirma.png)

---

## Ders 08 – Canlı Histogram Analizi

### Bu Derste Neler Yaptık?

- OpenCV kullanarak kameradan canlı görüntü aldık.
- Canlı görüntünün gri tonlamalı hâlini oluşturduk.
- Görüntü histogramını gerçek zamanlı olarak analiz ettik.
- Görüntü germe, histogram eşitleme ve CLAHE yöntemlerini denedik.
- Klavye tuşları ile farklı görüntü işleme modları arasında geçiş yaptık.

### Kullanılan Dosya

- `canli_histogram.py`

---

## Ders 09 – Gürültü Azaltma ve Filtreleme

### Bu Derste Neler Yaptık?

- Görüntülere Gaussian gürültüsü ekledik.
- Tuz-biber gürültüsü oluşturarak bozuk pikselleri inceledik.
- Ortalama, Gaussian ve Median filtrelerini uyguladık.
- PSNR değeri ile görüntü kalitesini ölçtük.
- Filtrelerin sonuçlarını karşılaştırarak en iyi filtreyi belirledik.
- Filtre boyutunu değiştirerek sonuçlardaki farklılıkları gözlemledik.

### Kullanılan Dosya

- `gurultu_azaltma.py`

### Görsel Sonuçlar

**Gaussian Gürültü Sonucu**

![Gaussian Gürültü Sonucu](Ders-09/gaussian_gurultu_sonucu.png)

**Tuz-Biber Gürültüsü Sonucu**

![Tuz-Biber Gürültüsü Sonucu](Ders-09/tuz_biber_gurultu_sonucu.png)

---

## Ders 10 – Morfolojik İşlemler

### Bu Derste Neler Yaptık?

- Morfolojik görüntü işleme yöntemlerini inceledik.
- Erosion ve Dilation işlemlerini uyguladık.
- Opening ve Closing yöntemlerini denedik.
- Görüntüdeki gürültüleri ve küçük nesneleri analiz ettik.
- Farklı morfolojik işlemlerin sonuçlarını karşılaştırdık.

### Kullanılan Dosya

- `morfolojik_islemler.py`

### Görsel Sonuç

![Morfolojik İşlemler](Ders-10/sonuc.png)

---

## Ders 11 – Canny ve Sobel ile Kenar Tespiti

### Bu Derste Neler Yaptık?

- Görüntüler üzerinde kenar tespiti gerçekleştirdik.
- Gaussian Blur ile görüntüdeki gürültüyü azalttık.
- Canny algoritmasını uyguladık.
- Sobel X ve Sobel Y yöntemleriyle kenarları farklı yönlerde tespit ettik.
- Farklı eşik değerlerinin sonuçlarını karşılaştırdık.

### Kullanılan Dosya

- `canny_sobel_kenar_tespiti.py`

### Görsel Sonuçlar

**Sonuç 1**

![Canny ve Sobel Sonuç 1](Ders-11/sonuc1.png)

**Sonuç 2**

![Canny ve Sobel Sonuç 2](Ders-11/sonuc2.png)

**Sonuç 3**

![Canny ve Sobel Sonuç 3](Ders-11/sonuc3.png)

---

## Ders 12 – Adaptif Eşikleme (Adaptive Thresholding)

### Bu Derste Neler Yaptık?

- Görüntüler üzerinde eşikleme yöntemlerini inceledik.
- Sabit eşikleme yöntemini uyguladık.
- Adaptive Mean ve Adaptive Gaussian yöntemlerini karşılaştırdık.
- Block Size ve C parametrelerinin sonuçlara etkisini gözlemledik.
- Farklı eşikleme yöntemleriyle görüntüleri analiz ettik.

### Kullanılan Dosya

- `adaptif_esikleme.py`

### Görsel Sonuç

![Adaptif Eşikleme](Ders-12/adaptif_esikleme_sonucu.png)

---

## Ders 13 – İleri Morfolojik Analiz

### Bu Derste Neler Yaptık?

- Farklı geometrik nesnelerden test görüntüsü oluşturduk.
- Erozyon ve Genişleme işlemlerini uyguladık.
- Opening ve Closing yöntemlerini inceledik.
- Morfolojik Gradyan yöntemiyle nesne sınırlarını analiz ettik.
- Top Hat ve Black Hat işlemlerini uyguladık.
- Farklı morfolojik işlemlerin sonuçlarını karşılaştırdık.
- Sekiz farklı görüntüyü tek bir sonuç panelinde gösterdik.

### Kullanılan Dosya

- `gelismis_morfoloji.py`

### Görsel Sonuç

![İleri Morfolojik Analiz](Ders-13/sonuc.png)

---

## Ders 14 – Renk Maskesi ve Morfoloji

### Bu Derste Neler Yaptık?

- HSV renk uzayını inceledik.
- Belirli renk aralıklarını kullanarak maskeleme yaptık.
- Trackbar kullanarak renk eşiklerini değiştirdik.
- Morfolojik işlemlerle maske üzerindeki gürültüleri azalttık.
- Renk tabanlı nesne tespiti gerçekleştirdik.

### Kullanılan Dosya

- `renk_maskesi_morfoloji.py`

### Görsel Sonuç

![Renk Maskesi ve Morfoloji](Ders-14/sonuc.png)

---

## Ders 15 – Nesne Tespiti ve Alan Filtresi

### Bu Derste Neler Yaptık?

- Görüntü üzerinde nesne tespiti gerçekleştirdik.
- Kontur (Contour) yöntemini kullandık.
- Nesnelerin alanlarını hesapladık.
- Alan filtresi uygulayarak küçük nesneleri ayırt ettik.
- Tespit edilen nesneleri sınırlayıcı kutularla gösterdik.

### Kullanılan Dosya

- `nesne_tespiti_alan_filtresi.py`

### Görsel Sonuç

![Nesne Tespiti ve Alan Filtresi](Ders-15/sonuc.png)

---

## Ders 16 – Nesne Takibi ve Çizgi Sayacı

### Bu Derste Neler Yaptık?

- Görüntü ve video üzerinde nesne takibi gerçekleştirdik.
- Nesnelerin hareketlerini takip ettik.
- Nesnelerin geçişlerini belirlemek için sanal çizgi kullandık.
- Çizgiyi geçen nesneleri saydık.
- Takip ve sayım sonuçlarını görüntü üzerinde gösterdik.

### Kullanılan Dosya

- `nesne_takibi_cizgi_sayaci.py`

### Görsel Sonuç

![Nesne Takibi ve Çizgi Sayacı](Ders-16/sonuc.png)

---

## Ders 17 – Etkileşimli Görüntü İşleme Arayüzü

### Bu Derste Neler Yaptık?

- Görüntü işleme işlemleri için etkileşimli bir arayüz geliştirdik.
- Video üzerinden nesne tespiti ve görüntü analizi yaptık.
- Parlaklık ve kontrast ayarlarını değiştirdik.
- Güven skoru değerini ayarladık.
- İşlenmiş görüntülerin ekran görüntüsünü kaydettik.
- Video kayıt işlemlerini uyguladık.

### Kullanılan Dosya

- `goruntu_isleme_arayuzu.py`

### Gerekli Video

- `people_cars.mp4`

### Görsel Sonuç

![Görüntü İşleme Arayüzü](Ders-17/goruntu_isleme_sonucu.png.png)

---

## Ders 18 – KVKK Yüz Maskeleme

### Bu Derste Neler Yaptık?

- Görüntü ve videolarda yüz tespiti gerçekleştirdik.
- Haar Cascade yöntemini kullandık.
- Yüzleri Blur, Mozaik ve Kapat yöntemleriyle maskeledik.
- Kişisel verilerin korunması açısından görüntü maskelemenin önemini inceledik.
- İşlenmiş görüntüleri kaydetmeyi uyguladık.

### Kullanılan Dosyalar

- `kvkk_maskeleme.py`
- `haarcascade_frontalface_default.xml`

---

## Ders 19 – Su Üstü Hedef Tespiti

### Bu Derste Neler Yaptık?

- Video üzerinde su üstündeki hedefleri tespit etmeyi denedik.
- Görüntü işleme teknikleriyle hedef bölgelerini analiz ettik.
- Renk tabanlı ve hareket tabanlı tespit yöntemlerini uyguladık.
- İki yöntemin sonuçlarını birleştirerek hedefleri belirledik.
- Tespit edilen hedefleri görüntü üzerinde işaretledik.

### Kullanılan Dosyalar

- `su_ustu_hedef_tespiti.py`
- `ship_video.mp4`

### Görsel Sonuç

![Su Üstü Hedef Tespiti](Ders-19/su_ustu_hedef_tespiti_sonucu.png)

---

## Ders 20 – Otonom Karar Destek Sistemi

### Bu Derste Neler Yaptık?

- YOLO kullanarak nesne tespiti gerçekleştirdik.
- Nesnelerin hareketlerini takip ettik.
- Nesnelere benzersiz ID değerleri atadık.
- Hedeflerin konumlarını analiz ettik.
- Otonom karar destek mantığını uyguladık.
- Analiz sonuçlarını ekrandaki bilgi panelinde gösterdik.

### Kullanılan Dosya

- `otonom_karar_destek.py`

### Görsel Sonuç

![Otonom Karar Destek Sistemi](Ders-20/otonom_karar_destek_sonucu.png.png)

---

## Ders 21 – YOLOv8 ile Nesne Tespiti

### Bu Derste Neler Yaptık?

- YOLOv8 kullanarak nesne tespiti gerçekleştirdik.
- Bilgisayardan resim ve video seçerek analiz yaptık.
- Farklı güven skorlarını (Confidence) inceledik.
- Tespit edilen nesneleri kutular ve etiketlerle gösterdik.
- Modelin performansını gözlemledik.

### Kullanılan Dosya

- `yolo_tespit.py`

### Görsel Sonuç

![YOLOv8 Nesne Tespiti](Ders-21/yolov8_sonucu.png.png)

---

## Ders 22 – Gerçek Zamanlı Yol Güvenliği Analizi

### Bu Derste Neler Yaptık?

- YOLO kullanarak araç tespiti gerçekleştirdik.
- Araçları takip ederek benzersiz ID değerleri oluşturduk.
- Araçları sol ve sağ şeritlere göre sınıflandırdık.
- Şeritlerdeki araç sayılarını hesapladık.
- Trafik yoğunluğunu analiz ettik.
- FPS ve işlem süresi değerlerini takip ettik.
- Analiz sonuçlarını JSON dosyasına kaydettik.

### Kullanılan Dosya

- `trafik_analizi.py`

### Gerekli Video

- `trafik.mp4`

### Çıktı Dosyası

- `ciktilar/trafik_analizi.json`

### Görsel Sonuç

### Görsel Sonuç

### Görsel Sonuç

![Ders 22 - Gerçek Zamanlı Yol Güvenliği Analizi](https://raw.githubusercontent.com/fatemara09-droid/Goruntu-Isleme-Workshop/main/Ders-22/ciktilar/trafik_analizi_sonucu.png.webp)

---

## 📊 Çıktılar

Uygulamalar sırasında oluşturulan çıktı dosyaları ilgili ders klasörlerinde saklanmaktadır.

Görsel sonuçlar, ilgili derslerin bölümlerinde gösterilmiştir.

## 🎯 Proje Amacı

Bu projenin amacı, Python ve OpenCV kullanarak temel ve ileri seviye görüntü işleme tekniklerini öğrenmek, farklı görüntü ve video uygulamaları geliştirmek ve teorik bilgileri pratik çalışmalarla pekiştirmektir.

## 👩‍💻 Geliştirici

Fatema
