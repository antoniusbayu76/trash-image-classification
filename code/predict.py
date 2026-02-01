import cv2
import numpy as np
import tensorflow as tf
import serial
import time

# === 0. Definisikan ulang Cast layer supaya dikenali saat load ===
class Cast(tf.keras.layers.Layer):
    def __init__(self, dtype="float32", **kwargs):
        super().__init__(**kwargs)
        self._dtype = dtype

    def call(self, inputs):
        return tf.cast(inputs, self._dtype)

    def get_config(self):
        config = super().get_config()
        config.update({"dtype": self._dtype})
        return config


# === 1. Inisialisasi Serial ke Arduino ===
try:
    ser = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)
    time.sleep(2)
    arduino_connected = True
    print("Serial connected to Arduino")
except:
    arduino_connected = False
    print("Arduino tidak terhubung")


# === 2. Load Model ===
MODEL_PATH = "D:/Kuliah/Semester 7/Skripsi/Models/EfficientNet B0/Try 5/efficientnet_b0_best.h5"
CLASS_NAMES = ["cardboard", "glass", "metal", "paper", "plastic", "trash", "none"]
CLASS_CHARS = ['a', 'b', 'c', 'd', 'e', 'f', 'n']

model = tf.keras.models.load_model(
    MODEL_PATH,
    custom_objects={"Cast": Cast},
    compile=False
)

IMG_SIZE = model.input_shape[1]
print(f"Model loaded dengan Cast layer. Input size: {IMG_SIZE}x{IMG_SIZE}")


# === 3. Inisialisasi Kamera ===
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    print("❌ Kamera tidak ditemukan.")
    exit()

print("🎥 Kamera siap. Tekan 'q' untuk keluar.")


# === 4. Variabel kontrol ===
prev_char = None
frame_count = 0
fps = 0
start_time = time.time()

SERIAL_DELAY = 0.8   
last_send_time = 0   


# === 5. Loop Realtime Inference ===
while True:
    ret, frame = cap.read()
    if not ret:
        print("Gagal membaca kamera.")
        break

    h, w, _ = frame.shape

    # === ROI tengah ===
    roi_size = 400
    x1 = w // 2 - roi_size // 2
    y1 = h // 2 - roi_size // 2
    x2 = x1 + roi_size
    y2 = y1 + roi_size
    roi = frame[y1:y2, x1:x2]

    # === Preprocess ===
    frame_rgb = cv2.cvtColor(roi, cv2.COLOR_BGR2RGB)
    img_resized = cv2.resize(frame_rgb, (IMG_SIZE, IMG_SIZE))
    img = np.expand_dims(img_resized, axis=0)

    # === Inference ===
    infer_start = time.time()
    preds = model.predict(img, verbose=0)[0]
    infer_time_ms = (time.time() - infer_start) * 1000

    pred_idx = np.argmax(preds)
    pred_label = CLASS_NAMES[pred_idx]
    pred_char = CLASS_CHARS[pred_idx]
    confidence = np.max(preds)

    # === Kirim ke Arduino ===
    current_time = time.time()
    if (
        arduino_connected
        and confidence > 0.7
        and pred_char != prev_char
        and (current_time - last_send_time) >= SERIAL_DELAY
    ):
        ser.write(pred_char.encode())
        prev_char = pred_char
        last_send_time = current_time
        print(f"Serial: {pred_char} ({pred_label}) [{confidence:.2f}]")

    # === FPS Counter ===
    frame_count += 1
    elapsed = time.time() - start_time
    if elapsed >= 1:
        fps = frame_count / elapsed
        frame_count = 0
        start_time = time.time()

    # === Display ===
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 255), 2)
    cv2.putText(frame, f"{pred_label} ({confidence*100:.1f}%)",
                (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(frame, f"FPS: {fps:.2f}",
                (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
    cv2.putText(frame, f"Infer: {infer_time_ms:.1f} ms",
                (20, 115), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 200, 255), 2)

    cv2.imshow("Realtime Classification + ROI", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# === 6. Cleanup ===
cap.release()
if arduino_connected:
    ser.close()
cv2.destroyAllWindows()
print("Program selesai.")
