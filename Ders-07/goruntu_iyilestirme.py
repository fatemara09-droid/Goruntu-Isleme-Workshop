
import cv2
import numpy as np
from pathlib import Path
import sys

# Ders-06 klasorundeki fonksiyonlari kullanma
ders06_yolu = Path(__file__).resolve().parents[1] / "Ders-06"
sys.path.append(str(ders06_yolu))

from histogram_analizi import histogram_ciz, ornek_uret


# 1. Goruntu germe
def germe(gri):
    return cv2.normalize(gri, None, 0, 255, cv2.NORM_MINMAX)


# 2. Histogram esitleme
def esitleme(gri):
    return cv2.equalizeHist(gri)


# 3. CLAHE uygulama
def clahe_uygula(gri, limit=2.5, kare=(8, 8)):
    clahe = cv2.createCLAHE(
        clipLimit=limit,
        tileGridSize=kare
    )
    return clahe.apply(gri)


# 4. Renkli goruntuye CLAHE uygulama
def renkli_clahe(bgr, limit=2.5, kare=(8, 8)):

    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB)

    l, a, b = cv2.split(lab)

    clahe = cv2.createCLAHE(
        clipLimit=limit,
        tileGridSize=kare
    )

    l_yeni = clahe.apply(l)

    return cv2.cvtColor(
        cv2.merge([l_yeni, a, b]),
        cv2.COLOR_LAB2BGR
    )


# 5. Yanlis renkli histogram esitleme
def renkli_yanlis_yol(bgr):

    b, g, r = cv2.split(bgr)

    return cv2.merge([
        cv2.equalizeHist(b),
        cv2.equalizeHist(g),
        cv2.equalizeHist(r)
    ])


# 6. Zor ornek goruntu uretme
def zor_ornek_uret(gen=320, yuk=240):

    rng = np.random.default_rng(7)

    sahne = np.full((yuk, gen), 128, np.uint8)

    for _ in range(40):

        x = int(rng.integers(10, gen - 10))
        y = int(rng.integers(10, yuk - 10))
        r = int(rng.integers(6, 18))

        cv2.circle(
            sahne,
            (x, y),
            r,
            int(rng.choice([95, 165])),
            -1
        )

    cv2.putText(
        sahne, "SOL", (30, 130),
        cv2.FONT_HERSHEY_SIMPLEX, 1.2, 165, 3
    )

    cv2.putText(
        sahne, "SAG", (200, 130),
        cv2.FONT_HERSHEY_SIMPLEX, 1.2, 95, 3
    )

    isik = np.tile(
        np.linspace(0.10, 1.45, gen, dtype=np.float32),
        (yuk, 1)
    )

    gri = np.clip(sahne * isik, 0, 255).astype(np.uint8)

    cv2.circle(gri, (285, 35), 12, 255, -1)

    return gri


# 7. Yerel kontrast hesaplama
def lokal_kontrast(gri, pencere=15):

    f = gri.astype(np.float32)

    ort = cv2.blur(f, (pencere, pencere))
    ort_kare = cv2.blur(f * f, (pencere, pencere))

    varyans = np.maximum(ort_kare - ort * ort, 0)

    return float(np.sqrt(varyans).mean())


# 8. Goruntu ve histogram paneli
def sutun(gri, baslik):

    ust = cv2.cvtColor(
        cv2.resize(gri, (256, 200)),
        cv2.COLOR_GRAY2BGR
    )

    cv2.putText(
        ust, baslik, (8, 22),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5, (0, 255, 255), 2
    )

    return np.vstack([ust, histogram_ciz(gri)])


# 9. Goruntu iyilestirme deneyi
def deney(gri, pencere_adi, baslik):

    sonuclar = [
        ("1. ORIJINAL", gri),
        ("2. GERME", germe(gri)),
        ("3. ESITLEME", esitleme(gri)),
        ("4. CLAHE", clahe_uygula(gri))
    ]

    print("=" * 66)
    print(f" {baslik}")
    print("=" * 66)

    for ad, g in sonuclar:

        print(
            f"  {ad:12} -> ortalama={g.mean():6.1f} "
            f"global std={g.std():5.1f} "
            f"yerel kontrast={lokal_kontrast(g):5.1f}"
        )

    panel = np.hstack([
        sutun(g, ad) for ad, g in sonuclar
    ])

    cv2.imshow(pencere_adi, panel)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# Ana program
if __name__ == "__main__":

    # Deney A: Dusuk kontrastli goruntu
    deney(
        ornek_uret("dusuk_kontrast"),
        "Deney A - Duzgun isik, dusuk kontrast",
        "DENEY A: DUZGUN ISIK, DUSUK KONTRAST"
    )

    print("\n[i] Basit durumda GERME bile yeterli.")
    print("[i] CLAHE burada fazla fark yaratmayabilir.")
    print("[i] Kapatmak icin herhangi bir tusa basin.\n")


    # Deney B: Dengesiz isik ve yansima
    deney(
        zor_ornek_uret(),
        "Deney B - Dengesiz isik ve yansima",
        "DENEY B: DENGESIZ ISIK VE YANSIMA"
    )

    print("\n[i] GERME: Parlak alan nedeniyle etkisi sinirli olabilir.")
    print("[i] ESITLEME: Global kontrasti artirir.")
    print("[i] CLAHE: Yerel kontrasti iyilestirmeye yardimci olur.")
    print("[i] Tek bir sayiya bakarak karar vermeyin.\n")


    # Deney C: Renkli goruntu karsilastirmasi
    proje_yolu = Path(__file__).resolve().parents[1]
    resim_yolu = proje_yolu / "veri" / "resim" / "ornek.jpg"

    renkli = cv2.imread(str(resim_yolu))

    if renkli is None:
        renkli = cv2.applyColorMap(
            zor_ornek_uret(),
            cv2.COLORMAP_OCEAN
        )

    renkli = cv2.resize(renkli, (320, 240))

    kiyas = np.hstack([
        renkli,
        renkli_yanlis_yol(renkli),
        renkli_clahe(renkli)
    ])

    for metin, x in [
        ("ORIJINAL", 10),
        ("YANLIS: BGR ESITLEME", 330),
        ("DOGRU: LAB + CLAHE", 650)
    ]:

        cv2.putText(
            kiyas,
            metin,
            (x, 22),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            2
        )

    print("[i] Renkli goruntudeki farklari inceleyin.")

    cv2.imshow(
        "Renkli goruntude dogru ve yanlis yol",
        kiyas
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()
