import cv2

# 1. Görüntüyü oku
img = cv2.imread("resim.jpg")
print(img.shape)

# 2. Gri tona çevir
gri = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3. Göster
cv2.namedWindow("Orijinal", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Orijinal", 450, 800)

cv2.namedWindow("Gri", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Gri", 450, 800)

cv2.imshow("Orijinal", img)
cv2.imshow("Gri", gri)

cv2.waitKey(0)
cv2.destroyAllWindows() 

# 4. Kaydet
cv2.imwrite("gri_resim.jpg", gri)