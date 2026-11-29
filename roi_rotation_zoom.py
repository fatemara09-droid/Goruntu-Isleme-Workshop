
import cv2
import numpy as np


def test_gorseli():
    g = np.full((360, 480, 3), 25, dtype=np.uint8)
    for i in range(0, 480, 40):
        cv2.line(g, (i, 0), (i, 360), (60, 60, 60), 1)
    for i in range(0, 360, 40):
        cv2.line(g, (0, i), (480, i), (60, 60, 60), 1)
    cv2.rectangle(g, (140, 100), (340, 260), (0, 140, 255), -1)
    cv2.circle(g, (240, 180), 55, (230, 60, 60), -1)
    cv2.putText(g, "ROI", (196, 192), cv2.FONT_HERSHEY_SIMPLEX,
                1.1, (255, 255, 255), 3)
    return g


gorsel = cv2.imread("veri/resim/ornek.jpg")
if gorsel is None:
    gorsel = test_gorseli()
gorsel = cv2.resize(gorsel, (480, 360))
h, w = gorsel.shape[:2]

x1, y1, x2, y2 = 120, 80, 360, 280
roi = gorsel[y1:y2, x1:x2]

roi_gosterim = gorsel.copy()
cv2.rectangle(roi_gosterim, (x1, y1), (x2, y2), (0, 255, 0), 2)
cv2.putText(roi_gosterim, "ROI", (x1, y1 - 8),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

print("Orijinal boyut :", gorsel.shape)
print("ROI boyutu     :", roi.shape)

roi_islenmis = gorsel.copy()
roi_islenmis[y1:y2, x1:x2] = cv2.GaussianBlur(
    roi_islenmis[y1:y2, x1:x2], (51, 51), 0)

merkez = (w // 2, h // 2)
ACI = 30
OLCEK = 1.0

M = cv2.getRotationMatrix2D(merkez, ACI, OLCEK)
dondurulmus = cv2.warpAffine(gorsel, M, (w, h),
                             borderValue=(20, 20, 20))
cv2.putText(dondurulmus, str(ACI) + " derece", (10, 28),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)


def dijital_zoom(kare, kat=2.0):
    yuk, gen = kare.shape[:2]
    yeni_g, yeni_y = int(gen / kat), int(yuk / kat)
    x0 = (gen - yeni_g) // 2
    y0 = (yuk - yeni_y) // 2
    kirpik = kare[y0:y0 + yeni_y, x0:x0 + yeni_g]
    return cv2.resize(kirpik, (gen, yuk), interpolation=cv2.INTER_LINEAR)


zoomlu = dijital_zoom(gorsel, 2.0)
cv2.putText(zoomlu, "2x dijital zoom", (10, 28),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

ust = np.hstack([roi_gosterim, roi_islenmis])
alt = np.hstack([dondurulmus, zoomlu])
panel = np.vstack([ust, alt])

for metin, konum in [("1. ROI secimi", (10, h - 12)),
                     ("2. Sadece ROI bulanik", (w + 10, h - 12)),
                     ("3. Dondurme", (10, 2 * h - 12)),
                     ("4. Dijital zoom", (w + 10, 2 * h - 12))]:
    cv2.putText(panel, metin, konum, cv2.FONT_HERSHEY_SIMPLEX,
                0.55, (255, 255, 255), 2)

cv2.imshow("2. Ders - ROI, Dondurme, Zoom", panel)
print("\n[i] Kapatmak için herhangi bir tuşa basın.")
cv2.waitKey(0)
cv2.destroyAllWindows()
