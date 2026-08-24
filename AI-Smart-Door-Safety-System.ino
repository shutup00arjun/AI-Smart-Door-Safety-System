#include <Servo.h>

Servo doorServo;

const int buttonPin = 2;
const int buzzerPin = 3;
const int servoPin  = 9;

char currentState = 'X';   // Start DISABLED
bool buzzerPlayed = false;

unsigned long lastSignalTime = 0;
const unsigned long timeout = 2000;

bool lastButtonState = HIGH;

void setup() {
  Serial.begin(9600);

  pinMode(buttonPin, INPUT_PULLUP);
  pinMode(buzzerPin, OUTPUT);

  doorServo.attach(servoPin);
  doorServo.write(0);
}

void loop() {

  // Read Python signal
  if (Serial.available() > 0) {
    currentState = Serial.read();
    lastSignalTime = millis();
  }

  // Disable if Python stops
  if (millis() - lastSignalTime > timeout) {
    currentState = 'X';
  }

  bool buttonState = digitalRead(buttonPin);

  // Detect button press edge (HIGH → LOW)
  if (lastButtonState == HIGH && buttonState == LOW) {

    if (currentState == 'X') {
      // Do nothing if Python not running
    }

    // ===== UNSAFE =====
    else if (currentState == 'L') {

      if (!buzzerPlayed) {
        tone(buzzerPin, 1000);
        delay(3000);
        noTone(buzzerPin);
        buzzerPlayed = true;
      }
      else {
        doorServo.write(45);
        delay(5000);
        doorServo.write(0);
        buzzerPlayed = false;
      }
    }

    // ===== SAFE =====
    else if (currentState == 'S') {
      doorServo.write(45);
      delay(5000);
      doorServo.write(0);
      buzzerPlayed = false;
    }
  }

  lastButtonState = buttonState;
}
