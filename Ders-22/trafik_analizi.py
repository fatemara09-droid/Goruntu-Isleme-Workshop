import time
import json
import os
from collections import defaultdict

import cv2
import numpy as np

try:
    from ultralytics import YOLO
except ImportError:
    print("ultralytics kurulu değil. pip install ultralytics")
    raise SystemExit(1)

try:
    import lap
except ImportError:
    print("lap paketi kurulu değil. pip install lap")
    raise SystemExit(1)


PENCERE = "22. Ders - Gercek Zamanli Yol Guvenligi Analizi"

ARAC_SINIFLARI = [2, 3, 5, 7]

SINIF_ADLARI = {
    2: "otomobil",
    3: "motosiklet",
    5: "otobus",
    7: "kamyon"
}


class Serit:
    def __init__(self, ad, poligon, renk):
        self.ad = ad
        self.poligon = np.array(poligon, dtype=np.int32)
        self.renk = renk
        self.gorulen_kimlikler = set()
        self.anlik = 0

    def icinde_mi(self, nokta):
        return cv2.pointPolygonTest(
            self.poligon,
            (float(nokta[0]), float(nokta[1])),
            False
        ) >= 0

    def ciz(self, kare):
        cv2.polylines(kare, [self.poligon], True, self.renk, 2)

        ortu = kare.copy()
        cv2.fillPoly(ortu, [self.poligon], self.renk)
        cv2.addWeighted(ortu, 0.10, kare, 0.90, 0, kare)

        x = int(self.poligon[0][0]) + 4
        y = int(self.poligon[0][1]) - 8

        cv2.putText(
            kare, self.ad, (x, y),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6,
            self.renk, 2
        )
        return kare

    @property
    def toplam(self):
        return len(self.gorulen_kimlikler)


def yogunluk_etiketi(anlik):
    if anlik >= 8:
        return "YOGUN", (0, 0, 255)
    if anlik >= 4:
        return "ORTA", (0, 165, 255)
    return "AKICI", (0, 255, 0)


def calistir(kaynak, model_adi="yolov8s.pt",
             hedef_genislik=960, kare_atlama=2, conf=0.4):

    print("[i] Model yukleniyor...")
    model = YOLO(model_adi)

    kap = cv2.VideoCapture(kaynak)

    if not kap.isOpened():
        print("[!] Video acilamadi:", kaynak)
        return

    ok, ilk = kap.read()

    if not ok:
        print("[!] Kare okunamadi.")
        kap.release()
        return

    h0, w0 = ilk.shape[:2]

    olcek = min(1.0, hedef_genislik / w0)
    GEN = int(w0 * olcek)
    YUK = int(h0 * olcek)

    kap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    seritler = [
        Serit(
            "SOL SERIT",
            [
                (int(GEN * 0.04), int(YUK * 0.44)),
                (int(GEN * 0.44), int(YUK * 0.44)),
                (int(GEN * 0.40), int(YUK * 0.97)),
                (int(GEN * 0.02), int(YUK * 0.97))
            ],
            (0, 255, 0)
        ),
        Serit(
            "SAG SERIT",
            [
                (int(GEN * 0.55), int(YUK * 0.42)),
                (int(GEN * 0.97), int(YUK * 0.42)),
                (int(GEN * 0.98), int(YUK * 0.97)),
                (int(GEN * 0.52), int(YUK * 0.97))
            ],
            (0, 0, 255)
        )
    ]

    izler = defaultdict(list)
    sure_gecmisi = []
    son_sonuc = None
    cikarim_ms = 0.0
    fps = 0.0
    kare_no = 0
    kayit = []

    onceki_zaman = time.perf_counter()

    while True:
        ok, kare = kap.read()

        if not ok:
            break

        if olcek < 1.0:
            kare = cv2.resize(kare, (GEN, YUK))

        kare_no += 1

        yeni_cikarim = (
            kare_no % kare_atlama == 0
            or son_sonuc is None
        )

        if yeni_cikarim:
            t0 = time.perf_counter()

            son_sonuc = model.track(
                kare,
                persist=True,
                conf=conf,
                classes=ARAC_SINIFLARI,
                tracker="bytetrack.yaml",
                verbose=False
            )[0]

            cikarim_ms = (
                time.perf_counter() - t0
            ) * 1000

        cizim = kare.copy()

        for serit in seritler:
            serit.anlik = 0
            cizim = serit.ciz(cizim)

        toplam_arac = 0
        aktif = set()

        if (
            son_sonuc.boxes is not None
            and son_sonuc.boxes.id is not None
        ):
            for kutu in son_sonuc.boxes:

                x1, y1, x2, y2 = map(
                    int, kutu.xyxy[0]
                )

                kimlik = int(kutu.id[0])
                sinif = int(kutu.cls[0])
                guven = float(kutu.conf[0])

                cx = (x1 + x2) // 2
                cy = (y1 + y2) // 2

                toplam_arac += 1
                aktif.add(kimlik)

                renk = (200, 200, 200)

                for serit in seritler:
                    if serit.icinde_mi((cx, cy)):
                        serit.anlik += 1
                        serit.gorulen_kimlikler.add(kimlik)
                        renk = serit.renk
                        break

                cv2.rectangle(
                    cizim, (x1, y1), (x2, y2),
                    renk, 2
                )

                etiket = "id:{} {} {:.2f}".format(
                    kimlik,
                    SINIF_ADLARI.get(sinif, "?"),
                    guven
                )

                cv2.putText(
                    cizim, etiket,
                    (x1, max(20, y1 - 5)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.45, renk, 2
                )

                if yeni_cikarim:
                    izler[kimlik].append((cx, cy))
                    izler[kimlik] = izler[kimlik][-22:]

                for i in range(1, len(izler[kimlik])):
                    cv2.line(
                        cizim,
                        izler[kimlik][i - 1],
                        izler[kimlik][i],
                        renk, 2
                    )

        if yeni_cikarim:
            for kimlik in list(izler):
                if kimlik not in aktif:
                    del izler[kimlik]

        simdi = time.perf_counter()
        sure_gecmisi.append(simdi - onceki_zaman)
        onceki_zaman = simdi
        sure_gecmisi = sure_gecmisi[-30:]

        if sum(sure_gecmisi) > 0:
            fps = len(sure_gecmisi) / sum(sure_gecmisi)

        cv2.rectangle(
            cizim, (0, 0), (GEN, 96),
            (0, 0, 0), -1
        )

        cv2.putText(
            cizim,
            "FPS: {:.1f}  Cikarim: {:.0f} ms  Arac: {}".format(
                fps, cikarim_ms, toplam_arac
            ),
            (12, 26),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55, (0, 255, 255), 2
        )

        panel_y = 0

        for serit in seritler:
            durum, durum_renk = yogunluk_etiketi(
                serit.anlik
            )

            cv2.circle(
                cizim, (18, 51 + panel_y),
                6, durum_renk, -1
            )

            cv2.putText(
                cizim,
                "{}: {} anlik / {} toplam [{}]".format(
                    serit.ad,
                    serit.anlik,
                    serit.toplam,
                    durum
                ),
                (32, 56 + panel_y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.52, serit.renk, 2
            )

            panel_y += 26

        cv2.imshow(PENCERE, cizim)

        if kare_no % 30 == 0:
            kayit.append({
                "kare": kare_no,
                "fps": round(fps, 1),
                "seritler": {
                    s.ad: {
                        "anlik": s.anlik,
                        "toplam": s.toplam
                    }
                    for s in seritler
                }
            })

        tus = cv2.waitKey(1) & 0xFF

        if tus == ord("q"):
            break

    kap.release()
    cv2.destroyAllWindows()

    print("\nANALIZ RAPORU")

    for serit in seritler:
        print(
            serit.ad,
            "Toplam arac:",
            serit.toplam
        )

    print("Son FPS:", round(fps, 1))
    print("Islenen kare:", kare_no)

    if kayit:
        os.makedirs("Ders-22/ciktilar", exist_ok=True)

        with open(
            "Ders-22/ciktilar/trafik_analizi.json",
            "w",
            encoding="utf-8"
        ) as f:
            json.dump(
                kayit, f,
                ensure_ascii=False,
                indent=2
            )

        print("[✓] Analiz raporu kaydedildi.")


if __name__ == "__main__":
    KAYNAK = "trafik.mp4"

    if not os.path.exists(KAYNAK):
        print("[!] Video bulunamadi:", KAYNAK)
    else:
        calistir(
            KAYNAK,
            kare_atlama=2,
            hedef_genislik=960,
            conf=0.4
        )