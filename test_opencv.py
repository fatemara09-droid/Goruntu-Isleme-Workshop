import sys, cv2, matplotlib, PIL
import numpy as np

print("Python :", sys.version.split()[0])
print("OpenCV :", cv2.__version__)
print("NumPy :", np.__version__)

# 300x400 piksellik siyah tuval
img = np.zeros((300, 400, 3), dtype=np.uint8)

cv2.circle(img, (200, 150), 60, (0, 255, 0), -1)

cv2.imshow("Workshop 2026", img)
cv2.waitKey(0)
cv2.destroyAllWindows()