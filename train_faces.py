
"""Train an LBPH face recognizer from a directory structure:
data/faces/<label>/*.jpg
Produces model at data/models/lbph_model.yml and a labels.json mapping.
"""
import cv2, os, json
import numpy as np

DATA_DIR = 'data/faces'
MODEL_DIR = 'data/models'
os.makedirs(MODEL_DIR, exist_ok=True)

def gather_images():
    images = []
    labels = []
    label_map = {}
    next_id = 0
    for label in os.listdir(DATA_DIR):
        path = os.path.join(DATA_DIR, label)
        if not os.path.isdir(path): continue
        if label not in label_map:
            label_map[label] = next_id
            next_id += 1
        for fn in os.listdir(path):
            if not fn.lower().endswith(('.png','.jpg','.jpeg')): continue
            img_path = os.path.join(path, fn)
            img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            if img is None: continue
            images.append(img)
            labels.append(label_map[label])
    return images, labels, label_map

def train_and_save():
    images, labels, label_map = gather_images()
    if not images:
        print('No training images found in', DATA_DIR)
        return
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = []
    face_labels = []
    for img, lbl in zip(images, labels):
        rects = face_cascade.detectMultiScale(img, scaleFactor=1.1, minNeighbors=5)
        if len(rects)==0:
            continue
        x,y,w,h = rects[0]
        face = img[y:y+h, x:x+w]
        face = cv2.resize(face, (200,200))
        faces.append(face)
        face_labels.append(lbl)
    if not faces:
        print('No faces detected in the provided images. Check your data/ faces.')
        return
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(face_labels))
    model_path = os.path.join(MODEL_DIR, 'lbph_model.yml')
    recognizer.write(model_path)
    with open(os.path.join(MODEL_DIR, 'labels.json'), 'w') as f:
        json.dump(label_map, f)
    print('Model saved to', model_path)
    print('Label map:', label_map)

if __name__ == '__main__':
    train_and_save()
