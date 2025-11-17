# ==============================================================================
# Gesture Volume Control - التحكم في الصوت بالإيماءات
# ==============================================================================

# ================== Import Libraries ==================
import cv2
import time
import numpy as np
import math
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import HandTrackingModule as htm


# ================== Constants ==================
CAMERA_INDEX = 0
DETECTION_CONFIDENCE = 0.7
MIN_DISTANCE = 20
MAX_DISTANCE = 150
MIN_VOLUME_THRESHOLD = 30

# UI Colors (BGR format)
COLOR_BLUE = (255, 0, 0)
COLOR_GREEN = (0, 255, 0)
COLOR_GRAY = (128, 128, 128)

# Volume Bar Dimensions
VOLUME_BAR_X1 = 50
VOLUME_BAR_Y1 = 150
VOLUME_BAR_X2 = 85
VOLUME_BAR_Y2 = 400


# ================== Initialize Camera ==================
cap = cv2.VideoCapture(CAMERA_INDEX)
if not cap.isOpened():
    print("Error: Cannot open camera or video file")
    exit()

# ================== Initialize Hand Detector ==================
hand_detector = htm.handDetector(detectionCon=DETECTION_CONFIDENCE)

# ================== Initialize Audio Interface ==================
devices = AudioUtilities.GetSpeakers()
interface = devices._dev.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))

# Get volume range
vol_range = volume.GetVolumeRange()
min_vol = vol_range[0]
max_vol = vol_range[1]
print(f"Volume range: {min_vol} dB - {max_vol} dB")

# ================== Initialize Variables ==================
vol = 0
vol_bar = 400
vol_per = 0
prev_time = 0


# ================== Main Loop ==================
while True:
    # Read frame from camera
    ret, img = cap.read()
    if not ret:
        print("Failed to grab frame")
        break
    
    # --------- Hand Detection ---------
    img = hand_detector.findHands(img)
    landmark_list, bbox = hand_detector.findPosition(img, draw=False)
    
    # --------- Process Hand Landmarks ---------
    if len(landmark_list) != 0:
        # Get coordinates of thumb (4) and index finger (8)
        x1, y1 = landmark_list[4][1], landmark_list[4][2]
        x2, y2 = landmark_list[8][1], landmark_list[8][2]
        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
        
        # Draw circles and line between fingers
        cv2.circle(img, (x1, y1), 5, COLOR_BLUE, cv2.FILLED)
        cv2.circle(img, (x2, y2), 5, COLOR_BLUE, cv2.FILLED)
        cv2.line(img, (x1, y1), (x2, y2), COLOR_BLUE, 2)
        cv2.circle(img, (cx, cy), 5, COLOR_BLUE, cv2.FILLED)
        
        # Calculate distance between fingers
        length = math.hypot(x2 - x1, y2 - y1)
        
        # Convert distance to volume level
        # Hand range: 20-150 pixels
        # Volume range: minVol to maxVol (dB)
        vol = np.interp(length, [MIN_DISTANCE, MAX_DISTANCE], [min_vol, max_vol])
        vol_bar = np.interp(length, [MIN_DISTANCE, MAX_DISTANCE], [VOLUME_BAR_Y2, VOLUME_BAR_Y1])
        vol_per = np.interp(length, [MIN_DISTANCE, MAX_DISTANCE], [0, 100])
        
        # Set volume
        volume.SetMasterVolumeLevel(vol, None)
        print(f"Distance: {int(length)} | Volume: {int(vol_per)}%")
        
        # Change color when fingers are very close
        if length < MIN_VOLUME_THRESHOLD:
            cv2.circle(img, (cx, cy), 5, COLOR_GREEN, cv2.FILLED)
    
    # --------- Draw Volume Bar ---------
    cv2.rectangle(img, (VOLUME_BAR_X1, VOLUME_BAR_Y1), (VOLUME_BAR_X2, VOLUME_BAR_Y2), COLOR_GRAY, 3)
    cv2.rectangle(img, (VOLUME_BAR_X1, int(vol_bar)), (VOLUME_BAR_X2, VOLUME_BAR_Y2), COLOR_GRAY, cv2.FILLED)
    cv2.putText(img, f'{int(vol_per)}%', (40, 450), cv2.FONT_HERSHEY_SIMPLEX, 1, COLOR_GRAY, 3)
    
    # --------- Calculate and Display FPS ---------
    current_time = time.time()
    fps = 1 / (current_time - prev_time)
    prev_time = current_time
    cv2.putText(img, f'FPS: {int(fps)}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, COLOR_BLUE, 2)
    
    # --------- Display Image ---------
    cv2.imshow('Gesture Volume Control', img)
    
    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# ================== Cleanup ==================
cap.release()
cv2.destroyAllWindows()


