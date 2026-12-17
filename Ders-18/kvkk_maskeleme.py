import os
import time
import cv2
import numpy as np

PENCERE = "18. Ders - KVKK Maskeleme"
YONTEMLER = ["blur", "mozaik", "kapat"]
MODEL_ADI = "haarcascade_frontalface_default.xml"

_siniflandirici = None


 
def yuz_modeli():
    global _siniflandirici

    if _siniflandirici is not None:
        return _siniflandirici

    yol = os.path.join(os.path.dirname(__file__), MODEL_ADI)

    _siniflandirici = cv2.CascadeClassifier(yol)

    if _siniflandirici.empty():
        print("[!] Yuz modeli yuklenemedi.")
        _siniflandirici = None
        return None

    print("[✓] Yuz modeli basariyla yuklendi.")
    return _siniflandirici

    if siniflandirici.empty():
        print("[!] Yuz modeli yuklenemedi.")
        return None

    _siniflandirici = siniflandirici
    print("[✓] Yuz modeli basariyla yuklendi.")
    return _siniflandirici


def yuz_bul(kare):
    model = yuz_modeli()

    if model is None:
        return []

    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
    gri = cv2.equalizeHist(gri)

    yuzler = model.detectMultiScale(
        gri,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    return [tuple(int(v) for v in yuz) for yuz in yuzler]


def plaka_adaylari_bul(kare):
    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
    gri = cv2.bilateralFilter(gri, 11, 17, 17)
    kenar = cv2.Canny(gri, 40, 200)

    cekirdek = cv2.getStructuringElement(
        cv2.MORPH_RECT, (19, 5)
    )

    kapali = cv2.morphologyEx(
        kenar, cv2.MORPH_CLOSE, cekirdek
    )

    konturlar, _ = cv2.findContours(
        kapali, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE
    )

    adaylar = []

    for kontur in konturlar:
        alan = cv2.contourArea(kontur)

        if not (600 < alan < 26000):
            continue

        x, y, w, h = cv2.boundingRect(kontur)

        if h == 0:
            continue

        oran = w / h
        doluluk = alan / (w * h)

        if 2.0 <= oran <= 6.0 and doluluk >= 0.35:
            adaylar.append((x, y, w, h))

    return adaylar


def tespit_et(kare):
    return {
        "yuz": yuz_bul(kare),
        "plaka": plaka_adaylari_bul(kare)
    }


def kutu_kirp(kare, kutu):
    x, y, w, h = [int(v) for v in kutu]
    H, W = kare.shape[:2]

    return (
        max(0, x),
        max(0, y),
        min(W, x + w),
        min(H, y + h)
    )


def genislet(kutu, oran=0.10):
    x, y, w, h = [int(v) for v in kutu]
    px = max(3, int(w * oran))
    py = max(3, int(h * oran))
    return x - px, y - py, w + 2 * px, h + 2 * py


def maskele(kare, kutular, yontem):
    sonuc = kare.copy()

    for tur in ("yuz", "plaka"):
        for kutu in kutular[tur]:
            kirp = kutu_kirp(sonuc, genislet(kutu))

            x0, y0, x1, y1 = kirp

            if x1 <= x0 or y1 <= y0:
                continue

            roi = sonuc[y0:y1, x0:x1]

            if yontem == "blur":
                k = max(3, int(min(roi.shape[:2]) * 0.6))
                if k % 2 == 0:
                    k += 1

                sonuc[y0:y1, x0:x1] = cv2.GaussianBlur(
                    roi, (k, k), 0
                )

            elif yontem == "mozaik":
                h, w = roi.shape[:2]

                kucuk = cv2.resize(
                    roi,
                    (max(1, w // 8), max(1, h // 8))
                )

                sonuc[y0:y1, x0:x1] = cv2.resize(
                    kucuk,
                    (w, h),
                    interpolation=cv2.INTER_NEAREST
                )

            else:
                cv2.rectangle(
                    sonuc, (x0, y0), (x1, y1),
                    (20, 20, 20), -1
                )

    return sonuc


def bilgi_seridi(gorsel, yontem, rapor):
    cv2.rectangle(
        gorsel, (0, 0), (gorsel.shape[1], 36),
        (0, 0, 0), -1
    )

    metin = (
        f"KVKK | Yontem: {yontem.upper()} | "
        f"Yuz: {rapor['yuz']} | Plaka: {rapor['plaka']}"
    )

    cv2.putText(
        gorsel, metin, (10, 24),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5, (0, 255, 255), 2
    )


def kaydet(gorsel, onek):
    os.makedirs("ciktilar", exist_ok=True)

    ad = os.path.join(
        "ciktilar",
        f"{onek}_{int(time.time())}.png"
    )

    cv2.imwrite(ad, gorsel)
    print("[+] Kaydedildi:", ad)


def resim_sec():
    import tkinter as tk
    from tkinter import filedialog

    kok = tk.Tk()
    kok.withdraw()
    kok.attributes("-topmost", True)

    yol = filedialog.askopenfilename(
        title="Maskelenecek resmi secin",
        filetypes=[
            ("Resim", "*.jpg *.jpeg *.png *.bmp *.webp")
        ]
    )

    kok.destroy()
    return yol


def video_sec():
    import tkinter as tk
    from tkinter import filedialog

    kok = tk.Tk()
    kok.withdraw()
    kok.attributes("-topmost", True)

    yol = filedialog.askopenfilename(
        title="Maskelenecek videoyu secin",
        filetypes=[
            ("Video", "*.mp4 *.avi *.mov *.mkv")
        ]
    )

    kok.destroy()
    return yol


def resmi_oku(yol):
    veri = np.fromfile(yol, dtype=np.uint8)
    return cv2.imdecode(veri, cv2.IMREAD_COLOR)


def ekrana_sigdir(gorsel, max_gen=1000, max_yuk=680):
    h, w = gorsel.shape[:2]
    olcek = min(1.0, max_gen / w, max_yuk / h)

    if olcek < 1:
        return cv2.resize(
            gorsel,
            (int(w * olcek), int(h * olcek)),
            interpolation=cv2.INTER_AREA
        )

    return gorsel


def kontrol_yazisi():
    print("""
    ----------------------------------------
    KONTROLLER
    y : Yontem degistir
    s : Maskelenmis resmi/kareyi kaydet
    q : Cikis
    ----------------------------------------
    """)


def calistir_resim():
    yol = resim_sec()

    if not yol:
        print("[!] Resim secilmedi.")
        return

    resim = resmi_oku(yol)

    if resim is None:
        print("[!] Resim okunamadi.")
        return

    kutular = tespit_et(resim)

    rapor = {
        "yuz": len(kutular["yuz"]),
        "plaka": len(kutular["plaka"])
    }

    print("Resim:", os.path.basename(yol))
    print("Bulunan yuz:", rapor["yuz"])
    print("Plaka adayi:", rapor["plaka"])

    indeks = 0
    kontrol_yazisi()

    while True:
        temiz = maskele(
            resim, kutular, YONTEMLER[indeks]
        )

        gosterim = ekrana_sigdir(temiz)
        bilgi_seridi(gosterim, YONTEMLER[indeks], rapor)

        cv2.imshow(PENCERE, gosterim)

        tus = cv2.waitKey(50) & 0xFF

        if tus == ord("q"):
            break

        elif tus == ord("y"):
            indeks = (indeks + 1) % len(YONTEMLER)

        elif tus == ord("s"):
            kaydet(temiz, "resim")

    cv2.destroyAllWindows()


def calistir_video(kaynak):
    kap = cv2.VideoCapture(kaynak)

    if not kap.isOpened():
        print("[!] Video acilamadi.")
        return

    indeks = 0
    kontrol_yazisi()

    while True:
        ok, kare = kap.read()

        if not ok:
            break

        kare = ekrana_sigdir(kare, 760, 470)
        kutular = tespit_et(kare)

        rapor = {
            "yuz": len(kutular["yuz"]),
            "plaka": len(kutular["plaka"])
        }

        temiz = maskele(
            kare, kutular, YONTEMLER[indeks]
        )

        bilgi_seridi(temiz, YONTEMLER[indeks], rapor)

        cv2.imshow(PENCERE, temiz)

        tus = cv2.waitKey(25) & 0xFF

        if tus == ord("q"):
            break

        elif tus == ord("y"):
            indeks = (indeks + 1) % len(YONTEMLER)

        elif tus == ord("s"):
            kaydet(temiz, "video")

    kap.release()
    cv2.destroyAllWindows()


def yontem_karsilastir():
    ornek = np.full((300, 800, 3), 60, dtype=np.uint8)

    for x in [60, 300, 540]:
        cv2.rectangle(
            ornek, (x, 100), (x + 180, 210),
            (110, 110, 120), -1
        )

        cv2.rectangle(
            ornek, (x + 40, 170), (x + 140, 196),
            (240, 240, 240), -1
        )

        cv2.putText(
            ornek, "34 ABC 12", (x + 44, 190),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.42, (20, 20, 20), 1
        )

    kutular = {
        "yuz": [],
        "plaka": plaka_adaylari_bul(ornek)
    }

    parcalar = [ornek.copy()]

    for yontem in YONTEMLER:
        parcalar.append(maskele(ornek, kutular, yontem))

    cv2.imshow(
        "18. Ders - Maskeleme Yontemleri",
        ekrana_sigdir(np.vstack(parcalar))
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    print("""
    ==========================================
       18. DERS - KVKK MASKELEME
    ------------------------------------------
       1 : Canli kamera
       2 : Bilgisayardan resim sec
       3 : Yontem karsilastirmasi
       4 : Bilgisayardan video sec
    ==========================================
    """)

    secim = input("Seciminiz (1/2/3/4): ").strip()

    if secim == "1":
        calistir_video(0)

    elif secim == "2":
        calistir_resim()

    elif secim == "3":
        yontem_karsilastir()

    elif secim == "4":
        yol = video_sec()
        if yol:
            calistir_video(yol)

    else:
        print("[!] Gecersiz secim.")
