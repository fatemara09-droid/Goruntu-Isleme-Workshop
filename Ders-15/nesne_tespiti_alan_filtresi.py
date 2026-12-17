import cv2
import numpy as np
import os


ASGARI_ALAN = 800


def sahne_uret():

    g = np.full((360, 520, 3), 30, dtype=np.uint8)

    # 1. Dikdortgen
    cv2.rectangle(g, (25, 40), (125, 135), (80, 200, 90), -1)

    # 2. Daire
    cv2.circle(g, (220, 85), 48, (90, 160, 230), -1)

    # 3. Ucgen
    ucgen = np.array([
        [340, 35],
        [285, 140],
        [395, 140]
    ], np.int32)

    cv2.fillPoly(g, [ucgen], (255, 100, 100))

    # 4. Besgen
    besgen = np.array([
        [465, 45],
        [505, 85],
        [490, 135],
        [440, 135],
        [425, 85]
    ], np.int32)

    cv2.fillPoly(g, [besgen], (200, 150, 50))

    # 5. Yildiz
    yildiz = np.array([
        [100, 190], [112, 220], [145, 220],
        [118, 240], [128, 275], [100, 255],
        [72, 275], [82, 240], [55, 220],
        [88, 220]
    ], np.int32)

    cv2.fillPoly(g, [yildiz], (0, 255, 255))

    # 6. Elips
    cv2.ellipse(
        g, (245, 230), (65, 35),
        25, 0, 360, (170, 90, 200), -1
    )

    # 7. Kucuk dikdortgen
    cv2.rectangle(
        g, (390, 190), (485, 270),
        (100, 220, 180), -1
    )

    # 8. Cizgiler
    cv2.line(
        g, (30, 320), (480, 320),
        (255, 255, 255), 5
    )

    # Gurultu noktalarini ekle
    rng = np.random.default_rng(15)

    for _ in range(100):
        x = int(rng.integers(0, 520))
        y = int(rng.integers(0, 360))

        cv2.circle(
            g, (x, y), 2,
            (200, 200, 200), -1
        )

    return g


def nesneleri_bul(kare, asgari_alan=ASGARI_ALAN):

    gri = cv2.cvtColor(
        kare, cv2.COLOR_BGR2GRAY
    )

    gri = cv2.GaussianBlur(
        gri, (5, 5), 0
    )

    _, maske = cv2.threshold(
        gri, 60, 255, cv2.THRESH_BINARY
    )

    cekirdek = cv2.getStructuringElement(
        cv2.MORPH_ELLIPSE, (5, 5)
    )

    maske = cv2.morphologyEx(
        maske, cv2.MORPH_OPEN, cekirdek
    )

    maske = cv2.morphologyEx(
        maske, cv2.MORPH_CLOSE, cekirdek
    )

    konturlar, _ = cv2.findContours(
        maske,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    nesneler = []

    for kontur in konturlar:

        alan = cv2.contourArea(kontur)

        if alan < asgari_alan:
            continue

        x, y, w, h = cv2.boundingRect(kontur)

        M = cv2.moments(kontur)

        if M["m00"] == 0:
            continue

        cx = int(M["m10"] / M["m00"])
        cy = int(M["m01"] / M["m00"])

        nesneler.append(
            (x, y, w, h, alan, (cx, cy))
        )

    nesneler.sort(
        key=lambda n: n[4],
        reverse=True
    )

    return nesneler, maske, len(konturlar)


def nesneleri_ciz(kare, nesneler):

    sonuc = kare.copy()

    for i, (x, y, w, h, alan, (cx, cy)) in enumerate(nesneler):

        # Bounding Box
        cv2.rectangle(
            sonuc,
            (x, y),
            (x + w, y + h),
            (0, 255, 0), 2
        )

        # Centroid
        cv2.circle(
            sonuc, (cx, cy), 5,
            (0, 0, 255), -1
        )

        cv2.line(
            sonuc, (cx - 12, cy),
            (cx + 12, cy), (0, 0, 255), 1
        )

        cv2.line(
            sonuc, (cx, cy - 12),
            (cx, cy + 12), (0, 0, 255), 1
        )

        etiket = f"#{i} Alan:{int(alan)}"

        ey = y if y >= 22 else y + 22

        cv2.rectangle(
            sonuc,
            (x, ey - 22),
            (min(x + len(etiket) * 9, 519), ey),
            (0, 255, 0), -1
        )

        cv2.putText(
            sonuc, etiket,
            (x + 3, ey - 6),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.45, (0, 0, 0), 1
        )

        oran = w / h

        cv2.putText(
            sonuc,
            f"Oran:{oran:.2f}",
            (x + 3, min(y + h + 16, 350)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.42, (255, 255, 0), 1
        )

    return sonuc


def alan_analizi(kare):

    print("\n" + "=" * 55)
    print("ALAN FILTRESI ANALIZI")
    print("=" * 55)

    for esik in [0, 20, 50, 800, 5000]:

        nesneler, _, ham_adet = nesneleri_bul(
            kare, esik
        )

        print(
            f"Esik: {esik:>5} | "
            f"Kontur: {ham_adet:>3} | "
            f"Nesne: {len(nesneler):>2}"
        )


def main():

    kare = sahne_uret()

    alan_analizi(kare)

    nesneler, maske, ham_adet = nesneleri_bul(kare)

    sonuc = nesneleri_ciz(kare, nesneler)

    print("\nBULUNAN NESNELER")
    print("-" * 55)

    for i, (x, y, w, h, alan, (cx, cy)) in enumerate(nesneler):

        print(
            f"#{i} | Alan: {int(alan)} | "
            f"Merkez: ({cx},{cy}) | "
            f"Boyut: {w}x{h}"
        )

    print("\nToplam kontur:", ham_adet)
    print("Kabul edilen nesne:", len(nesneler))

    maske3 = cv2.cvtColor(
        maske, cv2.COLOR_GRAY2BGR
    )

    cv2.putText(
        maske3,
        "MORFOLOJI SONRASI MASKE",
        (10, 26),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6, (0, 255, 255), 2
    )

    cv2.putText(
        sonuc,
        f"{len(nesneler)} NESNE BULUNDU",
        (10, 26),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6, (0, 255, 255), 2
    )

    panel = np.hstack([
        maske3,
        sonuc
    ])

    # Sonucu kaydet
    klasor = os.path.dirname(
        os.path.abspath(__file__)
    )

    dosya_yolu = os.path.join(
        klasor, "sonuc.png"
    )

    if cv2.imwrite(dosya_yolu, panel):
        print("\n[OK] Sonuc kaydedildi:", dosya_yolu)
    else:
        print("\n[HATA] Sonuc kaydedilemedi.")

    cv2.imshow(
        "15. Ders - Farkli Geometrik Nesneler",
        panel
    )

    print("\nKapatmak icin herhangi bir tusa basin.")

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

