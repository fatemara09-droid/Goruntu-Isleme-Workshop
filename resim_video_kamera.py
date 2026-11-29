
import cv2
import numpy as np


def resim_alma():
    YOL = "resim/renk.gif"
    gorsel = cv2.imread(YOL)

    if gorsel is None:
        print("Görsel Dosyası Boş Geldi, Lütfen Ayarlamayı Yapın")
        gorsel = np.zeros((300, 400, 3), dtype=np.uint8)
        cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1)
        cv2.circle(gorsel, (200, 150), 60, (0, 255, 0))

    yukseklik, genislik, kanal = gorsel.shape

    print("Gorselin Boyutları", gorsel.shape)
    print("Gorselin Yuksekliği", yukseklik)
    print("Gorselin Genisliği", genislik)
    print("Gorselin Kanal", kanal)

    cv2.imshow("1. Gorsel", gorsel)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def kamera_alma():
    print("Kamera Fonksiyonu Çalışmaya Başladı..")
    kamera = cv2.VideoCapture(0)

    if not kamera.isOpened():
        print("Kamera Çalışmadı")
        return

    while True:
        ok, kare = kamera.read()
        if not ok:
            break

        kare = cv2.resize(kare, (400, 300))
        kare = cv2.flip(kare, 1)
        cv2.imshow("Kamara Çalışıyor", kare)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    kamera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    print("Görüntü İşleme Workshop --> Resim Video Kamera Uygulaması")
    resim_alma()
    kamera_alma()
