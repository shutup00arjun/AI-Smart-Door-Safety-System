AI-Based Smart Door Safety System

🚗 Project Overview

The AI-Based Smart Door Safety System is an intelligent vehicle safety concept designed to reduce accidents caused by unsafe vehicle door opening, commonly known as dooring accidents. The system combines computer vision, artificial intelligence, and embedded control to determine whether it is safe for a vehicle door to be opened.

A camera continuously monitors the area around the vehicle door. The captured video is processed using Python, OpenCV, and the MobileNet SSD object-detection model. When a relevant object such as another vehicle, pedestrian, or cyclist is detected in the monitored area, the system identifies the condition as UNSAFE. When no relevant object is detected, the condition is classified as SAFE.

The AI decision is communicated to an Arduino UNO, which manages the door-control mechanism, push-button input, servo motor, and buzzer.

The project is developed as a prototype demonstrating how AI can be integrated into a vehicle safety mechanism and can potentially be adapted for real-world automotive applications.

---

🎯 Problem Statement

A vehicle door can become dangerous when it is opened into the path of an approaching vehicle, cyclist, pedestrian, or other road user. Drivers and passengers generally depend on mirrors, visual observation, or personal judgment before opening the door.

These methods may not always provide sufficient awareness, particularly in congested roads, poor visibility, or situations where an approaching object is outside the user's immediate field of view.

The proposed system introduces an additional intelligent safety layer that checks the surrounding environment before allowing the door to be opened.

---

💡 Proposed Solution

The system uses a camera and AI-based object detection to monitor the area beside and behind the vehicle door.

The basic operation is:

Camera → AI Object Detection → SAFE/UNSAFE Decision → Arduino → Door Control / Warning

When the user presses the door-control button:

- If the environment is SAFE, the servo motor moves to simulate opening the door.
- The servo remains at the open position for approximately 5 seconds.
- It then returns to its initial position.
- The system resets and waits for the next trigger.

When the environment is UNSAFE:

- The first button trigger activates the buzzer for approximately 3 seconds.
- The servo does not operate during this warning.
- The unsafe condition is retained for the next user action.
- If the button is triggered again according to the configured control logic, the system can provide a controlled override/opening action.
- After the operation, the servo returns to its initial position and the system resets.

This provides a combination of AI-based safety verification and user-controlled operation.

---

⭐ Novelty

The key concept of this project is the integration of real-time computer vision with conditional vehicle-door actuation.

Instead of providing only a warning, the proposed architecture places an intelligent decision layer between the user's door-opening request and the door actuator.

The main novel aspects are:

1. Real-time AI-based monitoring of the door-side environment.
2. Classification of the detected condition as SAFE or UNSAFE.
3. Conditional door-actuation control based on the AI decision.
4. Warning before unsafe door operation.
5. Controlled user-triggered override logic.
6. Automatic return of the door mechanism to its initial state.
7. Low-cost prototype architecture suitable for further development.
8. Potential integration with automotive electronic control systems.

«Core concept: The system does not simply detect an object; it uses the detection result to make a safety decision before door operation.»

---

⚙️ Working Principle

The camera captures the environment surrounding the vehicle door continuously. Each frame is processed using OpenCV and passed to the MobileNet SSD object-detection model. The model identifies objects within the camera view and provides confidence values and bounding-box coordinates.

When a relevant object is detected above the configured confidence threshold, the software generates an UNSAFE (L) signal. If no relevant object is detected, the software generates a SAFE (S) signal.

The Arduino receives these signals through serial communication. When the push button is triggered, the Arduino checks the latest safety state. For an unsafe condition, the buzzer provides a warning and the door mechanism remains closed during the warning period. For a safe condition, the servo motor rotates to simulate door opening and subsequently returns to its initial position. The system then resets and waits for another trigger.

---

🔄 System Flow

        CAMERA
           ↓
    VIDEO CAPTURE
           ↓
     OpenCV Processing
           ↓
   MobileNet SSD Model
           ↓
   Object Detection
           ↓
    ┌───────────────┐
    │ SAFE / UNSAFE │
    └───────┬───────┘
            ↓
      Serial Communication
            ↓
         ARDUINO
            ↓
       Push Button
            ↓
    ┌───────────────┐
    │ Safety Check  │
    └───────┬───────┘
            ↓
    ┌────────┴─────────┐
    ↓                  ↓
  SAFE              UNSAFE
    ↓                  ↓
 Servo Operation     Buzzer
    ↓                  ↓
 5 Seconds          Warning
    ↓                  ↓
 Servo Reset       Door Remains
                     Closed

---

🧠 Software

Python

Python is used as the primary computer-vision and AI-processing environment.

OpenCV

OpenCV is used for:

- Camera capture
- Image preprocessing
- Video-frame processing
- Object-detection visualization
- Displaying SAFE/UNSAFE status

MobileNet SSD

MobileNet SSD is used as the object-detection model. It provides real-time object detection with relatively low computational requirements compared with many larger detection models.

Serial Communication

Python communicates the safety decision to the Arduino using serial communication.

The prototype uses:

9600 baud

The main signals are:

L = UNSAFE
S = SAFE

---

🔌 Hardware Components

Component| Purpose
Arduino UNO| Embedded control unit
USB Camera| Surrounding-area monitoring
Servo Motor| Door movement simulation
Buzzer| Unsafe-condition warning
Push Button| User door-opening trigger
Connecting Wires| Electrical connections
Computer/Laptop| AI processing
Power Supply| Hardware power

---

🔧 Prototype Pin Configuration

The current prototype uses:

Push Button → Arduino Pin 2
Buzzer      → Arduino Pin 3
Servo       → Arduino Pin 9

The push button uses the Arduino's internal pull-up configuration.

The Arduino receives the AI safety status through the USB serial connection.

---

🚨 Safety Control Logic

SAFE condition

AI detects no relevant object
          ↓
        SAFE
          ↓
User presses button
          ↓
Servo moves to opening position
          ↓
Wait approximately 5 seconds
          ↓
Servo returns to initial position
          ↓
System resets

UNSAFE condition

AI detects relevant approaching object
          ↓
       UNSAFE
          ↓
User presses button
          ↓
Buzzer activates for approximately 3 seconds
          ↓
Door remains closed
          ↓
System waits for the next trigger
          ↓
Controlled operation according to system logic
          ↓
Servo resets

---

🛠️ Technologies Used

- Python
- OpenCV
- NumPy
- MobileNet SSD
- Arduino UNO
- Arduino IDE
- Servo Motor
- Buzzer
- Push Button
- Serial Communication
- Computer Vision
- Artificial Intelligence

---

📁 Suggested Repository Structure

AI-Smart-Door-Safety-System/
│
├── README.md
│
├── python/
│   ├── test_detection.py
│   ├── MobileNetSSD_deploy.prototxt
│   └── MobileNetSSD_deploy.caffemodel
│
├── arduino/
│   └── smart_door_safety.ino
│
├── hardware/
│   └── circuit_diagram.png
│
├── diagrams/
│   ├── system_architecture.png
│   └── working_flowchart.png
│
├── documentation/
│   ├── project_report.pdf
│   └── presentation.pptx
│
└── images/
    ├── prototype.jpg
    └── demonstration.jpg

---

📊 Prototype Operation

The prototype demonstrates the complete interaction between AI software and embedded hardware.

The camera observes the surrounding area and the computer-vision program processes the captured frames. The detection result is converted into a simple safety signal and transmitted to the Arduino. The Arduino then responds to a physical button trigger according to the current safety condition.

This demonstrates the feasibility of connecting an AI-based perception system with an embedded safety-control mechanism.

---

🌍 Real-World Implementation

For real vehicle implementation, the prototype Arduino and hobby servo would be replaced by an automotive-grade electronic control unit and door-lock/door-actuation interface. An automotive camera could be mounted near the side mirror, B-pillar, door frame, or another suitable location to monitor the relevant door-side area.

The AI processing could be implemented using an automotive-capable computing platform or integrated into an existing ADAS/vehicle-control architecture. Additional sensors such as radar or ultrasonic sensors could be incorporated to improve reliability under poor lighting, rain, or other challenging conditions.

The system would require extensive automotive validation, fail-safe design, cybersecurity assessment, functional-safety engineering, and regulatory testing before deployment in production vehicles.

---

💰 Prototype Cost

The academic prototype is designed to be low-cost because it uses readily available development hardware.

The major cost categories include:

- Arduino UNO
- Camera
- Servo motor
- Buzzer
- Push button
- Connecting wires
- Breadboard/prototyping components
- Computer for AI processing

The final real-world cost would depend heavily on the selected automotive camera, processor, sensors, ECU integration, door actuator, safety requirements, and production volume.

---

🌱 Sustainability and Engineering Ethics

The project connects with the principles of sustainable engineering and environmental ethics by applying technology to reduce preventable road accidents and improve transportation safety.

From an engineering-ethics perspective, human safety is treated as a primary design consideration. The system is designed to assist the user rather than replace human judgment completely.

The project also demonstrates responsible use of artificial intelligence by using automated perception for a clearly defined safety purpose.

---

⚠️ Current Limitations

The prototype has several limitations:

- Camera performance can vary with lighting conditions.
- Heavy rain, fog, or obstruction may affect detection.
- MobileNet SSD has limitations compared with newer object-detection models.
- The prototype uses a computer for AI processing.
- The servo motor represents the vehicle door mechanism rather than controlling an actual production door.
- The prototype has not undergone automotive safety certification.
- Real-world implementation requires extensive testing and validation.

---

🚀 Future Improvements

Future development can include:

1. Replace MobileNet SSD with a more advanced real-time detection model.
2. Add radar or ultrasonic sensor fusion.
3. Implement edge AI processing inside the vehicle.
4. Improve detection of approaching objects based on distance and speed.
5. Develop an automotive-grade ECU interface.
6. Integrate with the vehicle's existing Body Control Module.
7. Add fail-safe and diagnostic mechanisms.
8. Improve performance during night and adverse weather conditions.
9. Develop a production-ready door-lock interface.
10. Conduct controlled real-world vehicle testing.

---

🏭 Potential Applications

The concept can potentially be adapted for:

- Passenger cars
- Electric vehicles
- School buses
- Public transportation vehicles
- Fleet vehicles
- Commercial vehicles
- Smart mobility systems

---

📌 Project Status

Current Stage: Working prototype / proof of concept

The present implementation demonstrates the core concept using a camera, computer vision, Arduino, buzzer, push button, and servo-based door simulation.

The next stage is to develop a more robust automotive-grade prototype suitable for controlled vehicle testing.

---

👨‍💻 Project Purpose

This project was developed to explore the practical integration of Artificial Intelligence, Computer Vision, Embedded Systems, Automotive Safety, Sustainable Engineering, and Engineering Ethics into a single real-world safety application.

The long-term vision is to develop an intelligent safety layer that can be integrated into vehicle door systems to help prevent dooring-related accidents.

---

📜 Disclaimer

This repository contains a prototype and proof-of-concept implementation for educational, research, exhibition, and innovation purposes. It must not be directly connected to a production vehicle door without appropriate automotive engineering, safety validation, testing, certification, and regulatory approval.
