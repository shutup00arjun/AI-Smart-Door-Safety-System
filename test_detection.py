import cv2
import numpy as np
import serial
import time

# Change COM port if needed
arduino = serial.Serial("COM3", 9600)
time.sleep(2)

print("Smart Door Safety System Started...")

# Load model
net = cv2.dnn.readNetFromCaffe(
    "MobileNetSSD_deploy.prototxt",
    "MobileNetSSD_deploy.caffemodel"
)

CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
           "bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
           "dog", "horse", "motorbike", "person", "pottedplant",
           "sheep", "sofa", "train", "tvmonitor"]

DANGEROUS = ["person", "car", "bus", "motorbike", "bicycle", "train"]

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    (h, w) = frame.shape[:2]

    blob = cv2.dnn.blobFromImage(
        cv2.resize(frame, (300, 300)),
        0.007843,
        (300, 300),
        127.5
    )

    net.setInput(blob)
    detections = net.forward()

    status = 'S'  # Default SAFE

    for i in range(detections.shape[2]):
        confidence = detections[0, 0, i, 2]

        if confidence > 0.5:
            idx = int(detections[0, 0, i, 1])
            label = CLASSES[idx]

            box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
            (startX, startY, endX, endY) = box.astype("int")

            if label in DANGEROUS:
                status = 'L'
                color = (0, 0, 255)  # Red
            else:
                color = (0, 255, 0)  # Green

            cv2.rectangle(frame, (startX, startY), (endX, endY), color, 2)
            cv2.putText(frame, label, (startX, startY - 5),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

    # 🔥 IMPORTANT: Send continuously
    arduino.write(status.encode())

    cv2.putText(frame,
                "STATUS: " + ("UNSAFE" if status == 'L' else "SAFE"),
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255) if status == 'L' else (0, 255, 0),
                3)

    cv2.imshow("Smart Door Safety System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
