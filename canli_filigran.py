
import os

import cv2
import numpy as np

a = np.uint8([[250]])
b = np.uint8([[20]])

print("=" * 55)
print(" ARİTMETİK TUZAĞI")
print("=" * 55)
print("  NumPy   : 250 + 20 = " + str(int((a + b)[0][0])).rjust(3)
      + "   <- TAŞTI, başa döndü!")
print("  cv2.add : 250 + 20 = " + str(int(cv2.add(a, b)[0][0])).rjust(3)
      + "   <- DOYDU, 255'te kaldı")
print("\n  Kural: Görüntü aritmetiğinde cv2.add / cv2.subtract kullanın.\n")


def filigran_uret(genislik, yukseklik):
    kat = np.zeros((yukseklik, genislik, 3), dtype=np.uint8)
    cv2.rectangle(kat, (0, yukseklik - 46), (genislik, yukseklik),
                  (40, 20, 10), -1)
    cv2.putText(kat, "IYC Tech Workshop  |  Bilgisayarli Goru",
                (12, yukseklik - 16), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (255, 220, 120), 2)
    cv2.putText(kat, "Ali Cetinkaya", (genislik - 230, 34),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (120, 220, 255), 2)
    cv2.line(kat, (genislik - 232, 44), (genislik - 40, 44),
             (120, 220, 255), 2)
    return kat


def canli_filigran(kaynak=0):
    kap = cv2.VideoCapture(kaynak)
    if not kap.isOpened():
        print("[!] Kamera açılamadı. Video dosyası deneniyor...")
        kap = cv2.VideoCapture("veri/video/ornek.mp4")
        if not kap.isOpened():
            print("[!] Görüntü kaynağı bulunamadı.")
            return

    ok, kare = kap.read()
    if not ok:
        print("[!] Kare okunamadı.")
        return

    kare = cv2.resize(kare, (640, 480))
    h, w = kare.shape[:2]
    filigran = filigran_uret(w, h)

    saydamlik = 0.65
    parlaklik = 0

    print("""
    ------------------------------------------------------
     KONTROLLER
       + / -   : filigran saydamlığı
       w / s   : parlaklık artır / azalt  (cv2.add)
       k       : kareyi 'ciktilar/' klasörüne kaydet
       q       : çık
    ------------------------------------------------------
    """)

    sayac = 0
    while True:
        ok, kare = kap.read()
        if not ok:
            kap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue

        kare = cv2.resize(kare, (w, h))
        if kaynak == 0:
            kare = cv2.flip(kare, 1)

        if parlaklik != 0:
            sabit = np.full(kare.shape, abs(parlaklik), dtype=np.uint8)
            kare = cv2.add(kare, sabit) if parlaklik > 0 \
                else cv2.subtract(kare, sabit)

        sonuc = cv2.addWeighted(kare, 1.0, filigran, saydamlik, 0)

        cv2.putText(sonuc, "saydamlik=" + format(saydamlik, ".2f")
                    + "  parlaklik=" + format(parlaklik, "+d"),
                    (12, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 2)

        cv2.imshow("2. Ders - Canli Filigran", sonuc)

        tus = cv2.waitKey(1) & 0xFF
        if tus == ord("q"):
            break
        elif tus in (ord("+"), ord("=")):
            saydamlik = min(1.0, saydamlik + 0.05)
        elif tus == ord("-"):
            saydamlik = max(0.0, saydamlik - 0.05)
        elif tus == ord("w"):
            parlaklik = min(100, parlaklik + 5)
        elif tus == ord("s"):
            parlaklik = max(-100, parlaklik - 5)
        elif tus == ord("k"):
            os.makedirs("ciktilar", exist_ok=True)
            ad = "ciktilar/filigranli_" + str(sayac).zfill(3) + ".jpg"
            cv2.imwrite(ad, sonuc)
            print("  [✓] Kaydedildi: " + ad)
            sayac += 1

    kap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    canli_filigran(0)
