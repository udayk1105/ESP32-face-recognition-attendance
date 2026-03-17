# ESP32-CAM Face Recognition Attendance System

## What It Does
Automated attendance system that uses ESP32-CAM to capture 
real-time video stream. Python script performs face detection 
and recognition, then logs attendance automatically to an 
Excel sheet.

## Hardware Used
- ESP32-CAM module (OV2640 camera)
- FTDI module for UART communication and programming
- Breadboard and connecting wires

## Software Used
- Arduino IDE (ESP32-CAM firmware)
- Python 3.10
- Libraries: opencv-python, face_recognition, 
  mediapipe, openpyxl, numpy

## How It Works
1. ESP32-CAM connects to WiFi and streams live video
2. Python script captures frames from ESP32-CAM IP address
3. Mediapipe detects faces in each frame
4. face_recognition library matches face against stored images
5. If match found, name and timestamp logged to Excel sheet
6. Unknown faces are labeled UNKNOWN on live feed

## Performance
- Detection range: 25 cm to 70 cm (optimal at 45 cm)
- Attendance update response time: 2 seconds
- Works in varied lighting conditions

## Circuit Connection
- FTDI 5V → ESP32-CAM 5V
- FTDI GND → ESP32-CAM GND
- FTDI TX → ESP32-CAM U0R (RX)
- FTDI RX → ESP32-CAM U0T (TX)
- IO0 → GND during flashing

## Result
System successfully identifies registered individuals 
and marks attendance in real time. Unregistered faces 
are displayed as UNKNOWN.
```
