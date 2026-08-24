import cv2
import numpy as np
import serial
import time

# Connect Arduino (change COM port if needed)
arduino = serial.Serial('COM3', 9600)
time.sleep(2)

net = cv2.dnn.readNetFromCaffe(
    "MobileNetSSD_deploy.prototxt",
    "MobileNetSSD_deploy.caffemodel"
)

CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
           "bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
           "dog", "horse", "motorbike", "person", "pottedplant",
           "sheep", "sofa", "train", "tvmonitor"]

TARGET_CLASSES = ["person", "bicycle", "motorbike", "car", "bus", "train"]

cap = cv2.VideoCapture(0)

previous_area = 0
danger_active = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w = frame.shape[:2]

    blob = cv2.dnn.blobFromImage(
        cv2.resize(frame, (300, 300)),
        0.007843, (300, 300), 127.5
    )

    net.setInput(blob)
    detections = net.forward()

    danger = False

    for i in range(detections.shape[2]):
        confidence = detections[0, 0, i, 2]

        if confidence > 0.6:
            class_id = int(detections[0, 0, i, 1])
            label = CLASSES[class_id]

            if label not in TARGET_CLASSES:
                continue

            box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
            x1, y1, x2, y2 = box.astype("int")

            area = (x2 - x1) * (y2 - y1)

            # Check if object moving towards camera
            if area > previous_area * 1.2:
                danger = True

            previous_area = area

            cv2.rectangle(frame, (x1, y1), (x2, y2),
                          (255, 255, 0), 2)
            cv2.putText(frame,
                        label,
                        (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6, (255, 255, 0), 2)

    # Send signal only when state changes
    if danger and not danger_active:
        arduino.write(b'L')   # LOCK
        danger_active = True

    elif not danger and danger_active:
        arduino.write(b'S')   # SAFE
        danger_active = False

    cv2.imshow("Smart Door System", frame)

    if cv2.waitKey(30) == 27:
        break

cap.release()
cv2.destroyAllWindows()
