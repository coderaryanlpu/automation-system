
"""Face authentication using webcam and the trained LBPH model.
- Loads data/models/lbph_model.yml and labels.json
- Runs live webcam, recognizes faces, and prints label/confidence.
"""
import cv2, os, json, time

MODEL_DIR = 'data/models'
model_path = os.path.join(MODEL_DIR, 'lbph_model.yml')
labels_path = os.path.join(MODEL_DIR, 'labels.json')

if not os.path.exists(model_path):
    print('Model not found. Run train_faces.py first.')
    exit(1)
with open(labels_path, 'r') as f:
    label_map = json.load(f)
inv_map = {v:k for k,v in label_map.items()}

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read(model_path)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

cam = cv2.VideoCapture(0)
if not cam.isOpened():
    print('Cannot open webcam.')
    exit(1)
print('Press q to quit.')
last_match_time = 0
AUTH_THRESHOLD = 70.0  # lower is better (0 perfect). Tune in practice.

while True:
    ret, frame = cam.read()
    if not ret:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    rects = face_cascade.detectMultiScale(gray, 1.1, 5)
    for (x,y,w,h) in rects:
        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (200,200))
        label_id, conf = recognizer.predict(face)
        name = inv_map.get(str(label_id), inv_map.get(label_id, 'Unknown'))
        cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,0), 2)
        cv2.putText(frame, f"{name} {conf:.1f}", (x,y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)
        # rudimentary authentication decision
        if conf < AUTH_THRESHOLD and time.time() - last_match_time > 2:
            print('Authenticated:', name, 'confidence=', conf)
            last_match_time = time.time()
    cv2.imshow('Auth', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cam.release()
cv2.destroyAllWindows()
