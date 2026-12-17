import cv2
import numpy as np
import os


def test_gorseli_olustur():
    """Farkli geometrik nesnelerden test goruntusu olusturur."""

    img = np.zeros((400, 600), dtype=np.uint8)

    # Farkli geometrik nesneler
    cv2.rectangle(img, (40, 50), (180, 180), 255, -1)
    cv2.circle(img, (300, 110), 65, 255, -1)
    cv2.ellipse(img, (470, 110), (75, 45), 30, 0, 360, 255, -1)

    # Ic detaylar
    cv2.rectangle(img, (75, 85), (145, 145), 0, -1)
    cv2.circle(img, (300, 110), 25, 0, -1)

    # Alt bolumde kucuk nesneler
    for x in range(70, 550, 80):
        cv2.circle(img, (x, 290), 22, 255, -1)

    # Ince cizgiler
    cv2.line(img, (40, 350), (560, 350), 255, 4)
    cv2.line(img, (200, 230), (400, 390), 255, 3)

    # Gurultu ekleme
    rng = np.random.default_rng(13)
    for _ in range(120):
        x = int(rng.integers(0, 600))
        y = int(rng.integers(0, 400))
        img[y, x] = 255

    return img


def morfolojik_analiz(img):
    """Gelismis morfolojik islemleri uygular."""

    kernel = cv2.getStructuringElement(
        cv2.MORPH_ELLIPSE, (9, 9)
    )

    # 1. Erozyon
    erozyon = cv2.erode(img, kernel, iterations=1)

    # 2. Genisleme
    genisleme = cv2.dilate(img, kernel, iterations=1)

    # 3. Acma
    acma = cv2.morphologyEx(
        img, cv2.MORPH_OPEN, kernel
    )

    # 4. Kapama
    kapama = cv2.morphologyEx(
        img, cv2.MORPH_CLOSE, kernel
    )

    # 5. Morfolojik gradyan
    gradyan = cv2.morphologyEx(
        img, cv2.MORPH_GRADIENT, kernel
    )

    # 6. Top Hat
    top_hat = cv2.morphologyEx(
        img, cv2.MORPH_TOPHAT, kernel
    )

    # 7. Black Hat
    black_hat = cv2.morphologyEx(
        img, cv2.MORPH_BLACKHAT, kernel
    )

    return [
        img,
        erozyon,
        genisleme,
        acma,
        kapama,
        gradyan,
        top_hat,
        black_hat
    ]


def sonuc_paneli(sonuclar):
    """Sonuclari sekiz bolumlu panelde gosterir."""

    basliklar = [
        "Orijinal Goruntu",
        "Erozyon",
        "Genisleme",
        "Acma (Opening)",
        "Kapama (Closing)",
        "Morfolojik Gradyan",
        "Top Hat",
        "Black Hat"
    ]

    paneller = []

    for baslik, sonuc in zip(basliklar, sonuclar):

        goruntu = cv2.resize(
            sonuc, (300, 200)
        )

        goruntu = cv2.cvtColor(
            goruntu, cv2.COLOR_GRAY2BGR
        )

        cv2.rectangle(
            goruntu, (0, 0), (300, 32),
            (35, 35, 35), -1
        )

        cv2.putText(
            goruntu,
            baslik,
            (8, 23),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255, 255, 255),
            1,
            cv2.LINE_AA
        )

        paneller.append(goruntu)

    ust_satir = np.hstack(paneller[:4])
    alt_satir = np.hstack(paneller[4:])

    return np.vstack((ust_satir, alt_satir))


def main():

    print("13. DERS - GELISMIS MORFOLOJIK ANALIZ")
    print("-" * 45)

    img = test_gorseli_olustur()

    sonuclar = morfolojik_analiz(img)

    panel = sonuc_paneli(sonuclar)

    # Sonuc dosyasini ders klasorune kaydet
    klasor = os.path.dirname(
        os.path.abspath(__file__)
    )

    dosya_yolu = os.path.join(
        klasor, "sonuc.png"
    )

    if cv2.imwrite(dosya_yolu, panel):
        print("[OK] Sonuc resmi kaydedildi:", dosya_yolu)
    else:
        print("[HATA] Resim kaydedilemedi!")

    # Islem bilgileri
    print("\nUygulanan islemler:")

    print("1. Erozyon")
    print("2. Genisleme")
    print("3. Opening")
    print("4. Closing")
    print("5. Morphological Gradient")
    print("6. Top Hat")
    print("7. Black Hat")

    cv2.imshow(
        "13. Ders - Gelismis Morfolojik Analiz",
        panel
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
