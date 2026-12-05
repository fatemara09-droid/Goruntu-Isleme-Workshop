import cv2
import numpy as np
from pathlib import Path
import sys

# Ders-06 klasorundeki fonksiyonlari kullanma
ders06_yolu = Path(__file__).resolve().parents[1] / "Ders-06"
sys.path.append(str(ders06_yolu))

from histogram_analizi import histogram_ciz, histogram_yorumla


PENCERE = "Ders 08 - Canli Histogram"
YEDEK_VIDEO = "veri/video/ornek.mp4"


def calistir(kaynak=0):
    kap = cv2.VideoCapture(kaynak)
    kamera_mi = isinstance(kaynak, int)

    if not kap.isOpened():
        print("Kamera veya video acilamadi!")
        return

    kip = "orijinal"

    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )

    print("=" * 60)
    print("DERS 08 - CANLI HISTOGRAM")
    print("=" * 60)
    print("Tuslar:")
    print("  o : Orijinal goruntu")
    print("  g : Goruntu germe")
    print("  e : Histogram esitleme")
    print("  c : CLAHE")
    print("  q : Cikis")
    print("=" * 60)

    while True:
        ok, kare = kap.read()

        if not ok:
            if kamera_mi:
                print("Kameradan goruntu alinamadi.")
            else:
                print("Video sona erdi.")
            break

        gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)

        if kip == "germe":
            islenmis = cv2.normalize(
                gri, None, 0, 255, cv2.NORM_MINMAX
            )

        elif kip == "esitleme":
            islenmis = cv2.equalizeHist(gri)

        elif kip == "clahe":
            islenmis = clahe.apply(gri)

        else:
            islenmis = gri

        teshis, ort, std = histogram_yorumla(islenmis)

        # Goruntu bilgileri
        bilgi = f"Kip: {kip.upper()}"
        cv2.putText(
            kare, bilgi, (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7, (0, 255, 0), 2
        )

        # Histogram
        hist = histogram_ciz(
            islenmis,
            genislik=360,
            yukseklik=360
        )

        # Islenmis goruntu
        islenmis_renkli = cv2.cvtColor(
            islenmis, cv2.COLOR_GRAY2BGR
        )

        # Histogram penceresi
        cv2.imshow(PENCERE, hist)

        # Orijinal ve islenmis goruntu
        cv2.imshow("Orijinal Goruntu", kare)
        cv2.imshow("Islenmis Goruntu", islenmis_renkli)

        tus = cv2.waitKey(1) & 0xFF

        if tus == ord("q"):
            break

        elif tus == ord("o"):
            kip = "orijinal"

        elif tus == ord("g"):
            kip = "germe"

        elif tus == ord("e"):
            kip = "esitleme"

        elif tus == ord("c"):
            kip = "clahe"

    kap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    calistir(0)
 