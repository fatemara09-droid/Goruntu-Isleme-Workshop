# Görüntü İşleme Workshop Projesi

## Hakkında

Bu proje, İYC Tech Workshop Series kapsamında Python ve OpenCV kullanılarak hazırlanmıştır. Workshop süresince görüntü işleme tekniklerini öğrenmek ve uygulamalı çalışmalar geliştirmek amacıyla farklı projeler gerçekleştirilmiştir.

## Kullanılan Teknolojiler

- Python 3
- OpenCV
- NumPy
- Matplotlib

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

- [test_opencv.py](Ders-01/test_opencv.py)
- [resim_video_kamera.py](Ders-01/resim_video_kamera.py)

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

- [roi_rotation_zoom.py](Ders-02/roi_rotation_zoom.py)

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

- [canli_filigran.py](Ders-03/canli_filigran.py)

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

- [video_kenar_kayit.py](Ders-04/video_kenar_kayit.py)

---

## Ders 05 – Gri Tonlama (Grayscale)

### Bu Derste Neler Yaptık?

- Renkli görüntüyü OpenCV ile okuduk.
- Görüntüyü gri tonlamaya dönüştürdük.
- Renkli ve gri görüntü arasındaki farkı inceledik.
- Dönüştürülen görüntüyü bilgisayara kaydettik.
- Gri tonlamanın görüntü işlemedeki önemini öğrendik.

### Kullanılan Dosya

- [grayscale.py](Ders-05/grayscale.py)

---

## Görsel Dosyaları

- [resim.jpg](resim.jpg)
- [gri_resim.jpg](gri_resim.jpg)

## Çıktılar

Uygulamalar sırasında oluşturulan çıktı dosyaları `ciktilar` klasöründe saklanmaktadır.

## Proje Amacı

Bu projenin amacı, Python ve OpenCV kullanarak temel görüntü işleme tekniklerini öğrenmek, farklı görüntü ve video uygulamaları geliştirmek ve teorik bilgileri pratik çalışmalarla pekiştirmektir.

## Geliştirici

Fatema 