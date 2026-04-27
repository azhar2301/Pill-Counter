import cv2
import numpy as np
import os
import sys

# =========================
# AMBIL WARNA DARI app.py
# =========================
selected_color = "green"

if len(sys.argv) > 1:
    selected_color = sys.argv[1]


# =========================
# RANGE HSV WARNA
# =========================
if selected_color == "green":
    lower = np.array([35, 50, 50])
    upper = np.array([85, 255, 255])
    title = "Deteksi Obat Hijau"

elif selected_color == "red":
    lower = np.array([0, 120, 70])
    upper = np.array([10, 255, 255])
    title = "Deteksi Obat Merah"

elif selected_color == "yellow":
    lower = np.array([20, 100, 100])
    upper = np.array([35, 255, 255])
    title = "Deteksi Obat Kuning"

elif selected_color == "white":
    lower = np.array([0, 0, 200])
    upper = np.array([180, 40, 255])
    title = "Deteksi Obat Putih"

elif selected_color == "gray":
    lower = np.array([0, 0, 50])
    upper = np.array([180, 50, 200])
    title = "Deteksi Obat Abu-Abu"

else:
    lower = np.array([35, 50, 50])
    upper = np.array([85, 255, 255])
    title = "Deteksi Default"


# =========================
# OPEN CAMERA
# =========================
cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Kamera tidak terbaca")
        break

    # resize biar ringan
    frame = cv2.resize(frame, (640, 480))

    # convert ke HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # mask warna sesuai pilihan
    mask = cv2.inRange(hsv, lower, upper)

    # blur biar noise berkurang
    mask = cv2.GaussianBlur(mask, (5, 5), 0)

    # contour detection
    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    jumlah = 0

    for cnt in contours:
        area = cv2.contourArea(cnt)

        if area > 300:
            jumlah += 1

            x, y, w, h = cv2.boundingRect(cnt)

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

    # =========================
    # STOP CHECK
    # =========================
    if os.path.exists("stop.txt"):
        os.remove("stop.txt")
        break

    # tampilkan jumlah
    cv2.putText(
        frame,
        f"Jumlah Obat: {jumlah}",
        (180, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    cv2.imshow(title, frame)

    # ESC untuk keluar manual
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()