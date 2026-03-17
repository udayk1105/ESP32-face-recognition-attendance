
import cv2
import urllib.request
import numpy as np
import os
import face_recognition
import mediapipe as mp
from datetime import datetime
from openpyxl import Workbook, load_workbook
# Define paths and ESP32-CAM URL
path = r'D:\python\atttendance\image_folder' # Path to training images
url = 'http://192.168.132.211/capture' # ESP32-CAM IP (update as required)
attendance_file = "Attendance.xlsx"
# Check and initialize the Attendance Excel file
if not os.path.exists(attendance_file):
 workbook = Workbook()
 sheet = workbook.active
 sheet.title = "Attendance"
 sheet.append(["Name", "Time"])
 workbook.save(attendance_file)
# Load images and class names from the image folder
images = []
classNames = []
myList = os.listdir(path)
print(f"Loaded images: {myList}")
for cl in myList:
 curImg = cv2.imread(os.path.join(path, cl))
 rgb_img = cv2.cvtColor(curImg, cv2.COLOR_BGR2RGB)
 face_encoding = face_recognition.face_encodings(rgb_img)[0] # Get encoding of the
first face
 images.append(face_encoding)
 classNames.append(os.path.splitext(cl)[0])
print(f"Class names: {classNames}")
# Initialize Mediapipe Face Detection
mp_face_detection = mp.solutions.face_detection
mp_draw = mp.solutions.drawing_utils
# Function to mark attendance in Excel
def markAttendance(name):
 workbook = load_workbook(attendance_file)
 sheet = workbook.active
 name_list = [sheet.cell(row=i, column=1).value for i in range(2, sheet.max_row + 1)]
 if name not in name_list:
 now = datetime.now()
 dt_string = now.strftime('%H:%M:%S')
 sheet.append([name, dt_string])
 workbook.save(attendance_file)
 print(f"Attendance marked for {name} at {dt_string}")
# Face recognition function using face_recognition and Mediapipe
def recognize_faces(image):
 # Convert the image to RGB (face_recognition needs RGB)
 rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
 # Initialize Mediapipe for face detection (increase confidence for better accuracy)
 with mp_face_detection.FaceDetection(min_detection_confidence=0.75) as
face_detection:
 results = face_detection.process(rgb_image)
 if results.detections:
 for detection in results.detections:
 mp_draw.draw_detection(image, detection)
 # Find faces using face_recognition
 face_locations = face_recognition.face_locations(rgb_image)
 face_encodings = face_recognition.face_encodings(rgb_image, face_locations)
 for face_encoding in face_encodings:
 # Compare faces with higher tolerance for better accuracy
 matches = face_recognition.compare_faces(images, face_encoding, tolerance=0.45)
# Adjust tolerance value
 if True in matches:
 first_match_index = matches.index(True)
 name = classNames[first_match_index]
 return name, True
 return "UNKNOWN", False
# Stream from ESP32-CAM
while True:
 try:
 # Capture image from ESP32-CAM
 img_resp = urllib.request.urlopen(url)
 imgnp = np.array(bytearray(img_resp.read()), dtype=np.uint8)
 img = cv2.imdecode(imgnp, -1)
 # Recognize face using face_recognition and Mediapipe
 name, recognized = recognize_faces(img)
 if recognized:
 markAttendance(name)
 cv2.putText(img, name, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255,
0), 2)
 else:
 cv2.putText(img, "UNKNOWN", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1,
(0, 0, 255), 2)
 