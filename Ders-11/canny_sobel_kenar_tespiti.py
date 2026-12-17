import cv2
import numpy as np
import os


# Test goruntusu olusturma
def test_gorseli():
    rng = np.random.default_rng(42)

    g = np.full((300, 400), 40, dtype=np.uint8)

    cv2.rectangle(g, (30, 40), (130, 150), 200, -1)
    cv2.circle(g, (220, 95), 55, 130, -1)
    cv2.rectangle(g, (300, 40), (380, 150), 95, -1)
    cv2.circle(g, (90, 225), 45, 72, -1)
    cv2.ellipse(g, (230, 225), (70, 38), 0, 0, 360, 58, -1)
    cv2.line(g, (0, 282), (400, 282), 240, 3)

    gurultu = rng.normal(0, 12, g.shape).astype(np.float32)

    return np.clip(
        g.astype(np.float32) + gurultu,
        0,
        255
    ).astype(np.uint8)


# Goruntu uzerine yazi ekleme
def etiketle(gri, metin, alt_metin=""):

    g = (
        cv2.cvtColor(gri, cv2.COLOR_GRAY2BGR)
        if len(gri.shape) == 2
        else gri.copy()
    )

    cv2.putText(
        g,
        metin,
        (8, 22),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.52,
        (0, 255, 255),
        2
    )

    if alt_metin:
        cv2.putText(
            g,
            alt_metin,
            (8, 44),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.48,
            (150, 255, 150),
            1
        )

    return g


if __name__ == "__main__":

    # Sonuc klasorunu belirleme
    klasor = os.path.dirname(os.path.abspath(__file__))

    # 1. Goruntuyu yukleme
    gri = cv2.imread(
        "veri/resim/ornek.jpg",
        cv2.IMREAD_GRAYSCALE
    )

    if gri is None:
        print("[!] Harici resim bulunamadi.")
        print("[i] Test goruntusu olusturuluyor...")
        gri = test_gorseli()

    gri = cv2.resize(gri, (400, 300))

    # 2. Bulaniklastirmadan once Canny
    canny_bulaniksiz = cv2.Canny(gri, 80, 160)

    # 3. Gaussian Blur
    bulanik = cv2.GaussianBlur(gri, (5, 5), 0)

    # 4. Bulaniklastirmadan sonra Canny
    canny_bulanikli = cv2.Canny(bulanik, 80, 160)

    print("=" * 64)
    print("BULANIKLASTIRMANIN ETKISI")
    print("=" * 64)

    print(
        f"  Bulaniklastirmadan  : "
        f"{np.count_nonzero(canny_bulaniksiz):>7,} kenar pikseli"
    )

    print(
        f"  Bulaniklastirdiktan: "
        f"{np.count_nonzero(canny_bulanikli):>7,} kenar pikseli"
    )

    print("  -> Aradaki fark, kenar sanilan GURULTUDUR.")
    print("  -> cv2.Canny kendi icinde bulaniklastirma YAPMAZ!")

    panel1 = np.hstack([
        etiketle(gri, "1. ORIJINAL (gurultulu)"),
        etiketle(canny_bulaniksiz, "2. CANNY (bulanik yok)"),
        etiketle(bulanik, "3. GAUSS BULANIK"),
        etiketle(canny_bulanikli, "4. CANNY (bulanikli)")
    ])

    cv2.imwrite(
        os.path.join(klasor, "sonuc1.png"),
        panel1
    )

    print("[OK] sonuc1.png kaydedildi.")

    cv2.imshow(
        "11. Ders - Gaussian Blur ve Canny",
        panel1
    )

    print("\n[i] Devam icin bir tusa basin...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # 5. Sobel X ve Sobel Y
    sobel_x = cv2.Sobel(
        bulanik,
        cv2.CV_64F,
        1,
        0,
        ksize=3
    )

    sobel_y = cv2.Sobel(
        bulanik,
        cv2.CV_64F,
        0,
        1,
        ksize=3
    )

    sx = cv2.convertScaleAbs(sobel_x)
    sy = cv2.convertScaleAbs(sobel_y)

    buyukluk = cv2.convertScaleAbs(
        np.sqrt(sobel_x ** 2 + sobel_y ** 2)
    )

    panel2 = np.hstack([
        etiketle(bulanik, "GIRDI"),
        etiketle(sx, "SOBEL X (dikey kenar)"),
        etiketle(sy, "SOBEL Y (yatay kenar)"),
        etiketle(buyukluk, "BUYUKLUK sqrt(x2+y2)")
    ])

    print("\n[i] Sobel X dikey cizgileri yakalar.")
    print("[i] Sobel Y yatay cizgileri yakalar.")
    print("[i] Dairede her iki yon de bulunur.")

    cv2.imwrite(
        os.path.join(klasor, "sonuc2.png"),
        panel2
    )

    print("[OK] sonuc2.png kaydedildi.")

    cv2.imshow(
        "11. Ders - Sobel X ve Sobel Y",
        panel2
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # 6. Canny esik degerleri karsilastirmasi
    esikler = [
        (20, 60),
        (50, 150),
        (100, 200),
        (180, 300)
    ]

    parcalar = []

    print("\n" + "=" * 64)
    print("CANNY ESIK DEGERLERI")
    print("=" * 64)

    for alt, ust in esikler:

        e = cv2.Canny(bulanik, alt, ust)

        adet = np.count_nonzero(e)

        print(
            f"  ({alt:3}, {ust:3}) "
            f" -> {adet:>6,} kenar pikseli"
        )

        parcalar.append(
            etiketle(
                e,
                f"({alt}, {ust})",
                f"{adet:,} piksel"
            )
        )

    print("\nDusuk esik -> cok kenar, gurultu de dahil")
    print("Yuksek esik -> az kenar, zayif kenarlar kaybolur")
    print("Kural: alt esik yaklasik ust esigin yarisi")

    print("\nTest goruntusundeki kontrast degerleri:")
    print("+160, +90, +55, +32, +18")
    print("Esik arttikca zayif kenarlar kaybolur.")

    sonuc3 = np.hstack(parcalar)

    cv2.imwrite(
        os.path.join(klasor, "sonuc3.png"),
        sonuc3
    )

    print("[OK] sonuc3.png kaydedildi.")

    cv2.imshow(
        "11. Ders - Canny Esik Karsilastirmasi",
        sonuc3
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("\n" + "=" * 64)
    print("DERS 11 TAMAMLANDI")
    print("3 sonuc resmi Ders-11 klasorune kaydedildi.")
    print("=" * 64)
 