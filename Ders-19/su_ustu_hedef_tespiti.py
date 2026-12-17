import cv2
import numpy as np

PENCERE = "19. Ders - Su Ustu Hedef Tespiti"


def dengele(kare):
    lab = cv2.cvtColor(kare, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)

    l = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    ).apply(l)

    return cv2.cvtColor(
        cv2.merge([l, a, b]),
        cv2.COLOR_LAB2BGR
    )


def ufuk_ustunu_sil(maske, ufuk_orani):
    maske[:int(maske.shape[0] * ufuk_orani), :] = 0
    return maske


def su_rengini_ogren(kare, alt_oran=0.62):
    h, w = kare.shape[:2]

    su_bolgesi = dengele(kare)[int(h * alt_oran):, :]

    hsv = cv2.cvtColor(
        su_bolgesi,
        cv2.COLOR_BGR2HSV
    )

    piksel = hsv.reshape(-1, 3).astype(np.float64)

    ort = piksel.mean(axis=0)
    std = piksel.std(axis=0)

    alt = np.clip(
        ort - 2.2 * std,
        [0, 0, 0],
        [179, 255, 255]
    )

    ust = np.clip(
        ort + 2.2 * std,
        [0, 0, 0],
        [179, 255, 255]
    )

    return alt.astype(np.uint8), ust.astype(np.uint8)


def hedef_maskesi_renk(
    kare, su_alt, su_ust,
    ufuk_orani=0.48,
    parlama_esigi=238
):
    hsv = cv2.cvtColor(
        dengele(kare),
        cv2.COLOR_BGR2HSV
    )

    su_maskesi = cv2.inRange(
        hsv, su_alt, su_ust
    )

    hedef = cv2.bitwise_not(su_maskesi)

    _, parlama = cv2.threshold(
        hsv[:, :, 2],
        parlama_esigi,
        255,
        cv2.THRESH_BINARY
    )

    parlama = cv2.dilate(
        parlama,
        np.ones((5, 5), np.uint8),
        iterations=2
    )

    hedef = cv2.bitwise_and(
        hedef,
        cv2.bitwise_not(parlama)
    )

    hedef = ufuk_ustunu_sil(
        hedef, ufuk_orani
    )

    hedef = cv2.morphologyEx(
        hedef,
        cv2.MORPH_OPEN,
        cv2.getStructuringElement(
            cv2.MORPH_ELLIPSE, (5, 5)
        ),
        iterations=2
    )

    hedef = cv2.morphologyEx(
        hedef,
        cv2.MORPH_CLOSE,
        cv2.getStructuringElement(
            cv2.MORPH_ELLIPSE, (15, 15)
        )
    )

    return hedef, parlama


def arkaplan_cikarici():
    return cv2.createBackgroundSubtractorMOG2(
        history=320,
        varThreshold=42,
        detectShadows=False
    )


def hedef_maskesi_hareket(
    cikarici, kare, ufuk_orani=0.48
):
    maske = cikarici.apply(kare)

    _, maske = cv2.threshold(
        maske, 200, 255, cv2.THRESH_BINARY
    )

    maske = ufuk_ustunu_sil(
        maske, ufuk_orani
    )

    maske = cv2.morphologyEx(
        maske,
        cv2.MORPH_OPEN,
        cv2.getStructuringElement(
            cv2.MORPH_ELLIPSE, (5, 5)
        ),
        iterations=2
    )

    maske = cv2.morphologyEx(
        maske,
        cv2.MORPH_CLOSE,
        cv2.getStructuringElement(
            cv2.MORPH_ELLIPSE, (17, 17)
        )
    )

    return maske


def kesisim_maskesi(
    renk_maske,
    hareket_maske,
    asgari_hareket=30
):
    adet, etiketler = cv2.connectedComponents(
        renk_maske
    )

    if adet <= 1:
        return np.zeros_like(renk_maske)

    hareketli = etiketler[
        hareket_maske > 0
    ]

    sayilar = np.bincount(
        hareketli,
        minlength=adet
    )

    tutulacak = np.where(
        sayilar >= asgari_hareket
    )[0]

    tutulacak = tutulacak[tutulacak != 0]

    return np.isin(
        etiketler,
        tutulacak
    ).astype(np.uint8) * 255


def hedefleri_bul(
    maske,
    asgari_alan=250,
    azami_en_boy=12.0
):
    konturlar, _ = cv2.findContours(
        maske,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    hedefler = []

    for kontur in konturlar:

        alan = cv2.contourArea(kontur)

        if alan < asgari_alan:
            continue

        x, y, w, h = cv2.boundingRect(kontur)

        if h == 0 or w == 0:
            continue

        oran = max(w / h, h / w)

        if oran > azami_en_boy:
            continue

        doluluk = alan / (w * h)

        if doluluk < 0.22:
            continue

        M = cv2.moments(kontur)

        if M["m00"] == 0:
            continue

        cx = int(M["m10"] / M["m00"])
        cy = int(M["m01"] / M["m00"])

        hedefler.append({
            "kutu": (x, y, w, h),
            "merkez": (cx, cy),
            "alan": alan,
            "doluluk": doluluk
        })

    hedefler.sort(
        key=lambda t: t["alan"],
        reverse=True
    )

    return hedefler


def kucuk_panel(m, ad):
    k = cv2.cvtColor(
        cv2.resize(m, (320, 200)),
        cv2.COLOR_GRAY2BGR
    )

    cv2.putText(
        k,
        ad,
        (8, 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.48,
        (0, 255, 255),
        1
    )

    return k


def calistir(kaynak=None):

    kap = None
    kamera_mi = isinstance(kaynak, int)

    if kaynak is not None:
        kap = cv2.VideoCapture(kaynak)

        if not kap.isOpened():
            print("[!] Video acilamadi. Dosya yolunu kontrol edin.")
            return

    cikarici = arkaplan_cikarici()

    su_alt = None
    su_ust = None

    kip = "renk"
    ufuk = 0.48

    print("""
    ------------------------------------------------------
     19. DERS - SU USTU HEDEF TESPITI

     KONTROLLER

       1 : RENK tabanli tespit
       2 : HAREKET tabanli tespit (MOG2)
       3 : KESISIM (iki yontemin ortak karari)

       o : Su rengini yeniden ogren
       u : Ufuk cizgisini yukari tasi
       j : Ufuk cizgisini asagi tasi

       q : Cikis
    ------------------------------------------------------
    """)

    kare_no = 0

    while True:

        if kap is not None:

            ok, kare = kap.read()

            if not ok:

                if kamera_mi:
                    print("Kameradan kare alinamadi.")
                    break

                kap.set(cv2.CAP_PROP_POS_FRAMES, 0)

                cikarici = arkaplan_cikarici()

                su_alt = None
                su_ust = None

                continue

            kare = cv2.resize(
                kare, (640, 400)
            )

        else:
            break

        kare_no += 1

        if su_alt is None:

            su_alt, su_ust = su_rengini_ogren(kare)

            print(
                "Su rengi ogrenildi -> HSV alt={} ust={}".format(
                    su_alt.tolist(),
                    su_ust.tolist()
                )
            )

        renk_maske, parlama = hedef_maskesi_renk(
            kare, su_alt, su_ust, ufuk
        )

        hareket_maske = hedef_maskesi_hareket(
            cikarici, kare, ufuk
        )

        if kip == "renk":
            maske = renk_maske

        elif kip == "hareket":
            maske = hareket_maske

        else:
            maske = kesisim_maskesi(
                renk_maske,
                hareket_maske
            )

        hedefler = hedefleri_bul(maske)

        cizim = kare.copy()

        uy = int(kare.shape[0] * ufuk)

        cv2.line(
            cizim,
            (0, uy),
            (kare.shape[1], uy),
            (255, 255, 0),
            1
        )

        cv2.putText(
            cizim,
            "UFUK",
            (kare.shape[1] - 52, uy - 6),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.45,
            (255, 255, 0),
            1
        )

        for i, hedef in enumerate(hedefler[:5]):

            x, y, w, h = hedef["kutu"]

            renk = (
                (0, 0, 255)
                if i == 0
                else (0, 200, 255)
            )

            cv2.rectangle(
                cizim,
                (x, y),
                (x + w, y + h),
                renk,
                2
            )

            cv2.circle(
                cizim,
                hedef["merkez"],
                4,
                renk,
                -1
            )

            etiket = (
                "BIRINCIL HEDEF"
                if i == 0
                else "ADAY {}".format(i)
            )

            cv2.putText(
                cizim,
                "{} A:{}".format(
                    etiket,
                    int(hedef["alan"])
                ),
                (x, max(y - 8, 46)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                renk,
                2
            )

        cv2.rectangle(
            cizim,
            (0, 0),
            (640, 34),
            (0, 0, 0),
            -1
        )

        cv2.putText(
            cizim,
            "KIP: {}   HEDEF: {}".format(
                kip.upper(),
                len(hedefler)
            ),
            (10, 24),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 255),
            2
        )

        sag = np.vstack([
            kucuk_panel(
                renk_maske,
                "RENK MASKESI"
            ),
            kucuk_panel(
                hareket_maske,
                "HAREKET MASKESI"
            )
        ])

        cv2.imshow(
            PENCERE,
            np.hstack([cizim, sag])
        )

        tus = cv2.waitKey(30) & 0xFF

        if tus == ord("q"):
            break

        elif tus == ord("1"):
            kip = "renk"

        elif tus == ord("2"):
            kip = "hareket"

        elif tus == ord("3"):
            kip = "kesisim"

        elif tus == ord("o"):
            su_alt, su_ust = su_rengini_ogren(kare)

            print("Su rengi yeniden ogrenildi.")

        elif tus == ord("u"):
            ufuk = max(0.0, ufuk - 0.02)

        elif tus == ord("j"):
            ufuk = min(0.9, ufuk + 0.02)

        if cv2.getWindowProperty(
            PENCERE,
            cv2.WND_PROP_VISIBLE
        ) < 1:
            break

    if kap is not None:
        kap.release()

    cv2.destroyAllWindows()


if __name__ == "__main__":
    calistir("Ders-19/ship_video.mp4")
