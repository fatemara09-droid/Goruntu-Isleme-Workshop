import cv2
import numpy as np
import os


# ==========================================
# 1. NESNE TAKIP SINIFI
# ==========================================

class MerkezIzleyici:

    def __init__(self, sabir=15, azami_mesafe=90):
        self.sabir = sabir
        self.azami_mesafe = azami_mesafe

        self.sonraki_id = 0
        self.merkezler = {}
        self.kutular = {}
        self.kayip = {}

    @staticmethod
    def merkez_hesapla(kutu):
        x, y, w, h = kutu
        return (x + w // 2, y + h // 2)

    def ekle(self, kutu):
        nesne_id = self.sonraki_id

        self.merkezler[nesne_id] = self.merkez_hesapla(kutu)
        self.kutular[nesne_id] = kutu
        self.kayip[nesne_id] = 0

        self.sonraki_id += 1
        return nesne_id

    def sil(self, nesne_id):
        self.merkezler.pop(nesne_id, None)
        self.kutular.pop(nesne_id, None)
        self.kayip.pop(nesne_id, None)

    def kayip_artir(self, nesne_id):
        self.kayip[nesne_id] += 1

        if self.kayip[nesne_id] > self.sabir:
            self.sil(nesne_id)

    def merkez(self, nesne_id):
        return self.merkezler[nesne_id]

    def guncelle(self, kutular):

        gorulen = {}

        if len(kutular) == 0:
            for nesne_id in list(self.kayip):
                self.kayip_artir(nesne_id)
            return gorulen

        yeni_merkezler = [
            self.merkez_hesapla(k) for k in kutular
        ]

        if len(self.merkezler) == 0:
            for kutu in kutular:
                nesne_id = self.ekle(kutu)
                gorulen[nesne_id] = kutu

            return gorulen

        kimlikler = list(self.merkezler)

        eski = np.array(
            [self.merkezler[i] for i in kimlikler],
            dtype=float
        )

        yeni = np.array(yeni_merkezler, dtype=float)

        mesafeler = np.linalg.norm(
            eski[:, None, :] - yeni[None, :, :],
            axis=2
        )

        kullanilan_eski = set()
        kullanilan_yeni = set()

        for d in np.argsort(mesafeler, axis=None):

            i, j = np.unravel_index(
                d, mesafeler.shape
            )

            if mesafeler[i, j] > self.azami_mesafe:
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
                self.kayip_artir(nesne_id)

        for j, kutu in enumerate(kutular):

            if j not in kullanilan_yeni:
                nesne_id = self.ekle(kutu)
                gorulen[nesne_id] = kutu

        return gorulen


# ==========================================
# 2. CIZGI SAYACI
# ==========================================

class CizgiSayaci:

    def __init__(self, cizgi_y=260):

        self.cizgi_y = cizgi_y

        self.asagi = 0
        self.yukari = 0

        self.onceki_y = {}
        self.sayilanlar = set()

    def guncelle(self, izleyici):

        for nesne_id, (cx, cy) in izleyici.merkezler.items():

            if (
                nesne_id in self.onceki_y
                and nesne_id not in self.sayilanlar
            ):

                py = self.onceki_y[nesne_id]

                if py < self.cizgi_y <= cy:
                    self.asagi += 1
                    self.sayilanlar.add(nesne_id)

                elif py >= self.cizgi_y > cy:
                    self.yukari += 1
                    self.sayilanlar.add(nesne_id)

            self.onceki_y[nesne_id] = cy

        for nesne_id in list(self.onceki_y):

            if nesne_id not in izleyici.merkezler:
                del self.onceki_y[nesne_id]
                self.sayilanlar.discard(nesne_id)

        return self.asagi, self.yukari


# ==========================================
# 3. HAREKETLI SAHNE
# ==========================================

def hareketli_sahne(kare_no, genislik=640, yukseklik=400):

    g = np.full(
        (yukseklik, genislik, 3),
        35,
        dtype=np.uint8
    )

    # Yol alani
    cv2.rectangle(
        g, (20, 0), (300, yukseklik),
        (55, 55, 55), -1
    )

    # Yol cizgileri
    cv2.line(
        g, (160, 0), (160, yukseklik),
        (0, 75, 100), 2
    )

    for x in (90, 230):
        for y in range(0, yukseklik, 50):
            cv2.line(
                g, (x, y), (x, y + 25),
                (75, 75, 75), 2
            )

    # Hareket eden nesneler
    araclar = [
        (40, 4, 0, 44, 78, (90, 180, 240), 1),
        (110, 6, 260, 44, 85, (120, 220, 130), 1),
        (180, 3, 120, 46, 80, (200, 130, 220), -1),
        (250, 5, 380, 42, 74, (240, 190, 90), -1),
    ]

    tur = yukseklik + 200

    for x, hiz, faz, w, h, renk, yon in araclar:

        konum = (kare_no * hiz + faz) % tur - 100

        if yon == 1:
            y = konum
        else:
            y = yukseklik - konum - h

        if x == 250 and 90 <= y <= 104:
            continue

        cv2.rectangle(
            g,
            (x, y),
            (x + w, y + h),
            renk,
            -1
        )

        cam = y + h - 22 if yon == 1 else y + 8

        cv2.rectangle(
            g,
            (x + 6, cam),
            (x + w - 6, cam + 14),
            (30, 30, 30),
            -1
        )

    return g


# ==========================================
# 4. NESNE TESPITI
# ==========================================

def nesneleri_bul(kare, asgari_alan=900):

    gri = cv2.cvtColor(
        kare, cv2.COLOR_BGR2GRAY
    )

    gri = cv2.GaussianBlur(
        gri, (5, 5), 0
    )

    _, maske = cv2.threshold(
        gri, 80, 255,
        cv2.THRESH_BINARY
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

    kutular = []

    for kontur in konturlar:

        alan = cv2.contourArea(kontur)

        if alan < asgari_alan:
            continue

        kutu = cv2.boundingRect(kontur)
        kutular.append(kutu)

    return kutular, maske


# ==========================================
# 5. HER NESNE ICIN FARKLI RENK
# ==========================================

def id_rengi(nesne_id):

    rng = np.random.default_rng(
        nesne_id * 977 + 13
    )

    return tuple(
        int(c) for c in rng.integers(70, 255, 3)
    )


# ==========================================
# 6. ANA PROGRAM
# ==========================================

def calistir():

    izleyici = MerkezIzleyici(
        sabir=15,
        azami_mesafe=90
    )

    sayac = CizgiSayaci(
        cizgi_y=260
    )

    izler = {}

    kare_no = 0
    son_kare = None

    pencere = "16. Ders - Nesne Takibi"

    print("""
    ---------------------------------------------
       16. DERS - NESNE TAKIBI
    ---------------------------------------------
       ID: Nesne kimligi
       Iz: Nesnenin hareket yolu
       Sari cizgi: Nesne sayma cizgisi

       q: Cikis
    ---------------------------------------------
    """)

    while True:

        kare = hareketli_sahne(kare_no)
        kare_no += 1

        kutular, maske = nesneleri_bul(kare)

        takip_edilen = izleyici.guncelle(kutular)

        asagi, yukari = sayac.guncelle(izleyici)

        # Sayim cizgisi
        cv2.line(
            kare,
            (0, sayac.cizgi_y),
            (640, sayac.cizgi_y),
            (0, 220, 255),
            2
        )

        cv2.putText(
            kare,
            "SAYIM CIZGISI",
            (10, sayac.cizgi_y - 8),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 220, 255),
            1
        )

        # Nesneleri ciz
        for nesne_id, (x, y, w, h) in takip_edilen.items():

            renk = id_rengi(nesne_id)
            merkez = izleyici.merkez(nesne_id)

            cv2.rectangle(
                kare,
                (x, y),
                (x + w, y + h),
                renk,
                2
            )

            cv2.circle(
                kare,
                merkez,
                5,
                renk,
                -1
            )

            etiket = "ID: {}".format(nesne_id)

            etiket_y = max(y - 8, 18)

            cv2.putText(
                kare,
                etiket,
                (x, etiket_y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                renk,
                2
            )

            # Hareket izini kaydet
            izler.setdefault(nesne_id, []).append(merkez)

            izler[nesne_id] = izler[nesne_id][-28:]

        # Hareket izlerini ciz
        for nesne_id, noktalar in izler.items():

            renk = id_rengi(nesne_id)

            for i in range(1, len(noktalar)):

                cv2.line(
                    kare,
                    noktalar[i - 1],
                    noktalar[i],
                    renk,
                    2
                )

        # Silinen nesnelerin izlerini temizle
        for eski_id in list(izler):

            if eski_id not in izleyici.merkezler:
                del izler[eski_id]

        # Bilgi paneli
        cv2.rectangle(
            kare,
            (0, 0),
            (640, 40),
            (0, 0, 0),
            -1
        )

        bilgi = (
            "Aktif: {}  Toplam ID: {}  Asagi: {}  Yukari: {}"
        ).format(
            len(takip_edilen),
            izleyici.sonraki_id,
            asagi,
            yukari
        )

        cv2.putText(
            kare,
            bilgi,
            (10, 26),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 255, 255),
            2
        )

        # Maske paneli
        maske3 = cv2.cvtColor(
            cv2.resize(maske, (320, 200)),
            cv2.COLOR_GRAY2BGR
        )

        cv2.putText(
            maske3,
            "TESPIT MASKESI",
            (8, 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )

        kare[200:400, 320:640] = maske3

        son_kare = kare.copy()

        cv2.imshow(pencere, kare)

        tus = cv2.waitKey(30) & 0xFF

        if tus == ord("q"):
            break

        if cv2.getWindowProperty(
            pencere, cv2.WND_PROP_VISIBLE
        ) < 1:
            break

    # Sonucu kaydet
    if son_kare is not None:

        klasor = os.path.dirname(
            os.path.abspath(__file__)
        )

        dosya = os.path.join(
            klasor, "sonuc.png"
        )

        cv2.imwrite(dosya, son_kare)

        print("\n[OK] Sonuc kaydedildi:", dosya)

    print("\n========== OZET ==========")
    print("Toplam kimlik:", izleyici.sonraki_id)
    print("Asagi gecen:", sayac.asagi)
    print("Yukari gecen:", sayac.yukari)

    cv2.destroyAllWindows()


if __name__ == "__main__":
    calistir()
