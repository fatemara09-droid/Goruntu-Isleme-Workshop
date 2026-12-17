import cv2
import numpy as np
import math

PENCERE = "20. Ders - Otonom Karar Destek Sistemi"

VIDEO_DOSYASI = "ship_video.mp4"

GEN = 640
YUK = 400


class MerkezIzleyici:
    def __init__(self, sabir=18, azami_mesafe=110):
        self.sabir = sabir
        self.azami_mesafe = azami_mesafe
        self.sonraki_id = 0
        self.merkezler = {}
        self.kutular = {}
        self.kayip = {}

    @staticmethod
    def _merkez_hesapla(kutu):
        x, y, w, h = kutu
        return (x + w // 2, y + h // 2)

    def _ekle(self, kutu):
        nesne_id = self.sonraki_id
        self.merkezler[nesne_id] = self._merkez_hesapla(kutu)
        self.kutular[nesne_id] = kutu
        self.kayip[nesne_id] = 0
        self.sonraki_id += 1
        return nesne_id

    def _kayip_artir(self, nesne_id):
        self.kayip[nesne_id] += 1
        if self.kayip[nesne_id] > self.sabir:
            del self.merkezler[nesne_id]
            del self.kutular[nesne_id]
            del self.kayip[nesne_id]

    def merkez(self, nesne_id):
        return self.merkezler[nesne_id]

    def guncelle(self, kutular):
        gorulen = {}

        if len(kutular) == 0:
            for nesne_id in list(self.kayip):
                self._kayip_artir(nesne_id)
            return gorulen

        yeni_merkezler = [self._merkez_hesapla(k) for k in kutular]

        if len(self.merkezler) == 0:
            for kutu in kutular:
                gorulen[self._ekle(kutu)] = kutu
            return gorulen

        kimlikler = list(self.merkezler)
        eski = np.array([self.merkezler[i] for i in kimlikler], dtype=float)
        yeni = np.array(yeni_merkezler, dtype=float)

        D = np.linalg.norm(
            eski[:, None, :] - yeni[None, :, :], axis=2
        )

        kullanilan_eski = set()
        kullanilan_yeni = set()

        for d in np.argsort(D, axis=None):
            i, j = np.unravel_index(d, D.shape)

            if D[i, j] > self.azami_mesafe:
                break

            if i in kullanilan_eski or j in kullanilan_yeni:
                continue

            nesne_id = kimlikler[i]
            self.merkezler[nesne_id] = yeni_merkezler[j]
            self.kutular[nesne_id] = kutular[j]
            self.kayip[nesne_id] = 0

            gorulen[nesne_id] = kutular[j]
            kullanilan_eski.add(i)
            kullanilan_yeni.add(j)

        for i, nesne_id in enumerate(kimlikler):
            if i not in kullanilan_eski:
                self._kayip_artir(nesne_id)

        for j, kutu in enumerate(kutular):
            if j not in kullanilan_yeni:
                gorulen[self._ekle(kutu)] = kutu

        return gorulen


def dengele(kare):
    lab = cv2.cvtColor(kare, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)

    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )

    l = clahe.apply(l)

    return cv2.cvtColor(
        cv2.merge([l, a, b]),
        cv2.COLOR_LAB2BGR
    )


def su_rengini_ogren(kare, alt_oran=0.62):
    h = kare.shape[0]

    hsv = cv2.cvtColor(
        dengele(kare)[int(h * alt_oran):, :],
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


def hedef_maskesi_renk(kare, su_alt, su_ust):
    hsv = cv2.cvtColor(dengele(kare), cv2.COLOR_BGR2HSV)

    hedef = cv2.bitwise_not(
        cv2.inRange(hsv, su_alt, su_ust)
    )

    _, parlama = cv2.threshold(
        hsv[:, :, 2],
        238,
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

    hedef[:int(hedef.shape[0] * 0.40), :] = 0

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

    return hedef


def hedefleri_bul(maske, asgari_alan=550, azami_en_boy=6.0):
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

        if max(w / h, h / w) > azami_en_boy:
            continue

        if alan / (w * h) < 0.22:
            continue

        M = cv2.moments(kontur)

        if M["m00"] == 0:
            continue

        hedefler.append({
            "kutu": (x, y, w, h),
            "merkez": (
                int(M["m10"] / M["m00"]),
                int(M["m01"] / M["m00"])
            ),
            "alan": alan
        })

    hedefler.sort(
        key=lambda t: t["alan"],
        reverse=True
    )

    return hedefler


class KomutUretici:
    def __init__(self, goruntu_genisligi, tolerans_orani=0.10):
        self.merkez_x = goruntu_genisligi // 2
        self.tolerans = int(goruntu_genisligi * tolerans_orani)

    def uret(self, hedef_merkez):
        if hedef_merkez is None:
            return "HEDEF YOK - TARAMA", 0, (120, 120, 120)

        sapma = hedef_merkez[0] - self.merkez_x

        if sapma < -self.tolerans:
            return "SOLA DON", sapma, (0, 200, 255)

        if sapma > self.tolerans:
            return "SAGA DON", sapma, (0, 200, 255)

        return "ILERI GIT", sapma, (0, 255, 0)


class YasakBolge:
    def __init__(self, poligon):
        self.poligon = np.array(poligon, dtype=np.int32)

    def ihlal_mi(self, nokta):
        return cv2.pointPolygonTest(
            self.poligon,
            (float(nokta[0]), float(nokta[1])),
            False
        ) >= 0

    def ciz(self, kare, alarm=False):
        renk = (0, 0, 255) if alarm else (0, 140, 255)

        cv2.polylines(
            kare, [self.poligon], True, renk, 3
        )

        ortu = kare.copy()
        cv2.fillPoly(ortu, [self.poligon], renk)

        cv2.addWeighted(
            ortu, 0.18, kare, 0.82, 0, kare
        )

        return kare


def hud_ciz(kare, komut, sapma, renk, hedef, alarm):
    h, w = kare.shape[:2]
    mx = w // 2

    cv2.line(
        kare, (mx, 0), (mx, h), (90, 90, 90), 1
    )

    if hedef is not None:
        cv2.circle(kare, hedef, 8, renk, 2)

    cv2.rectangle(
        kare, (0, 0), (w, 70), (0, 0, 0), -1
    )

    cv2.putText(
        kare,
        "KOMUT: " + komut,
        (12, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        renk,
        2
    )

    cv2.putText(
        kare,
        "Sapma: {:+d} px".format(sapma),
        (12, 57),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (200, 220, 255),
        1
    )

    if alarm:
        cv2.rectangle(
            kare, (0, 0), (w - 1, h - 1),
            (0, 0, 255), 6
        )

        cv2.putText(
            kare,
            "ALARM: YASAK BOLGE IHLALI!",
            (50, h - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2
        )

    return kare


def calistir(kaynak):
    kap = cv2.VideoCapture(kaynak)

    if not kap.isOpened():
        print("[!] Video acilamadi:", kaynak)
        return

    komutcu = KomutUretici(GEN)

    izleyici = MerkezIzleyici(
        sabir=18,
        azami_mesafe=110
    )

    yasak = YasakBolge([
        (int(GEN * 0.52), int(YUK * 0.46)),
        (int(GEN * 0.97), int(YUK * 0.52)),
        (int(GEN * 0.90), int(YUK * 0.96)),
        (int(GEN * 0.45), int(YUK * 0.88))
    ])

    su_alt = None
    su_ust = None
    kare_no = 0

    print("OTONOM KARAR DESTEK SISTEMI")
    print("Video baslatildi.")
    print("Cikmak icin Q tusuna basin.")

    while True:
        ok, kare = kap.read()

        if not ok:
            kap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            su_alt = None
            continue

        kare = cv2.resize(kare, (GEN, YUK))
        kare_no += 1

        if su_alt is None:
            su_alt, su_ust = su_rengini_ogren(kare)

        maske = hedef_maskesi_renk(
            kare, su_alt, su_ust
        )

        hedefler = hedefleri_bul(maske)

        kutular = [
            h["kutu"] for h in hedefler[:6]
        ]

        takip = izleyici.guncelle(kutular)

        merkez = (
            hedefler[0]["merkez"]
            if hedefler else None
        )

        komut, sapma, renk = komutcu.uret(merkez)

        alarm = (
            merkez is not None
            and yasak.ihlal_mi(merkez)
        )

        cizim = kare.copy()
        yasak.ciz(cizim, alarm)

        for nesne_id, (x, y, w, h) in takip.items():
            merkez_nesne = izleyici.merkez(nesne_id)
            ihlal = yasak.ihlal_mi(merkez_nesne)

            kutu_renk = (
                (0, 0, 255) if ihlal else (0, 255, 120)
            )

            cv2.rectangle(
                cizim,
                (x, y),
                (x + w, y + h),
                kutu_renk,
                2
            )

            cv2.putText(
                cizim,
                "ID: {}".format(nesne_id),
                (x, max(y - 8, 88)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                kutu_renk,
                2
            )

        cizim = hud_ciz(
            cizim, komut, sapma, renk, merkez, alarm
        )

        maske3 = cv2.cvtColor(
            cv2.resize(maske, (320, 400)),
            cv2.COLOR_GRAY2BGR
        )

        cv2.putText(
            maske3,
            "HEDEF MASKESI",
            (8, 22),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 255),
            1
        )

        cv2.imshow(
            PENCERE,
            np.hstack([cizim, maske3])
        )

        if cv2.waitKey(30) & 0xFF == ord("q"):
            break

        if cv2.getWindowProperty(
            PENCERE, cv2.WND_PROP_VISIBLE
        ) < 1:
            break

    kap.release()
    cv2.destroyAllWindows()
    print("Video tamamlandi.")


if __name__ == "__main__":
    calistir(VIDEO_DOSYASI)
 