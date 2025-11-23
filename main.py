import cv2
import datetime
import time

# --- 1. SETUP ---
# Load the pre-trained models (Cascades)
# Ensure these XML files are in the same folder as this script
smile_cascade = cv2.CascadeClassifier("haarcascade_smile.xml")
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

# Capture video from webcam (0 is usually the default camera)
video = cv2.VideoCapture(0)

# Setup for the "Auto-Selfie" feature
last_photo_time = 0
photo_cooldown = 4  # Seconds to wait before taking another photo

print("Starting Smart Smile Detector... Press 'ESC' to quit.")

while True:
    # Read the frame
    check, frame = video.read()
    if not check:
        break

    # Convert to grayscale for detection (runs faster)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces first
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    # --- 2. LOGIC OPTIMIZATION (ROI) ---
    for (x, y, w, h) in faces:
        # Draw a GREEN rectangle around the face
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        # Create the Region of Interest (ROI)
        # We only look for smiles INSIDE the face, not the whole wall behind you!
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        # Detect smiles within the face ROI
        # Increased minNeighbors to 30 to filter out fake smiles/noise
        smiles = smile_cascade.detectMultiScale(roi_gray, scaleFactor=1.8, minNeighbors=30)

        for (sx, sy, sw, sh) in smiles:
            # Draw a YELLOW rectangle around the smile
            cv2.rectangle(roi_color, (sx, sy), (sx+sw, sy+sh), (0, 255, 255), 2)
            
            # Add a label
            cv2.putText(frame, "Smile Detected!", (x, y - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

            # --- 3. NEW FEATURE: AUTO-SELFIE ---
            current_time = time.time()
            # Check if enough time has passed since the last photo
            if current_time - last_photo_time > photo_cooldown:
                timestamp = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
                filename = f"Selfie_{timestamp}.png"
                cv2.imwrite(filename, frame)
                print(f"Snapshot saved: {filename}")
                last_photo_time = current_time

    # Display output window
    cv2.imshow('Smart Smile Selfie Snapper', frame)

    # Stop if ESC key is pressed
    key = cv2.waitKey(30) & 0xff
    if key == 27:
        break

# Release the VideoCapture object and close windows
video.release()
cv2.destroyAllWindows()