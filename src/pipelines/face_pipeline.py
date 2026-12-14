
import dlib
import numpy as np
import face_recognition_models
import streamlit as st

from sklearn.svm import SVC
from src.database.db import get_all_students


@st.cache_resource
def load_dlib_models():
    detector = dlib.get_frontal_face_detector()

    sp = dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )

    facerec = dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()
    )

    return detector, sp, facerec


def get_face_embeddings(image_np):
    detector, sp, facerec = load_dlib_models()

    # Ensure the image is a valid RGB image
    image_np = np.asarray(image_np)

    if image_np.ndim != 3 or image_np.shape[2] != 3:
        return []

    image_np = image_np.astype(np.uint8)

    # Convert RGB image to grayscale for face detection
    gray = np.ascontiguousarray(
        np.mean(image_np, axis=2).astype(np.uint8)
    )

    # Detect faces
    faces = detector(gray, 1)

    encodings = []

    for face in faces:
        shape = sp(image_np, face)

        face_descriptor = facerec.compute_face_descriptor(
            image_np, shape, 1
        )

        encodings.append(np.array(face_descriptor))

    return encodings


@st.cache_resource
def get_trained_model():
    X = []
    y = []

    student_db = get_all_students()

    if not student_db:
        return None

    for student in student_db:
        embedding = student.get("face_embedding")
        student_id = student.get("student_id")

        if embedding is not None and student_id is not None:
            X.append(np.array(embedding, dtype=np.float64))
            y.append(student_id)

    if len(X) == 0:
        return None

    unique_students = list(dict.fromkeys(y))

    clf = None

    # Train SVM only when multiple students exist
    if len(unique_students) >= 2:
        clf = SVC(
            kernel="linear",
            probability=True,
            class_weight="balanced"
        )

        clf.fit(X, y)

    return {
        "clf": clf,
        "X": X,
        "y": y
    }


def train_classifier():
    st.cache_resource.clear()

    model_data = get_trained_model()

    return bool(model_data)


def predict_attendance(class_image_np):
    encodings = get_face_embeddings(class_image_np)

    detected_students = {}

    # No face detected
    if len(encodings) == 0:
        return {}, [], 0

    model_data = get_trained_model()

    if not model_data:
        return {}, [], len(encodings)

    clf = model_data["clf"]
    X_train = model_data["X"]
    y_train = model_data["y"]

    all_students = list(dict.fromkeys(y_train))

    if len(all_students) == 0:
        return {}, [], len(encodings)

    for encoding in encodings:

        # Predict student ID
        if clf is not None:
            predicted_id = clf.predict([encoding])[0]
        else:
            # Only one student registered
            predicted_id = all_students[0]

        # Get embeddings belonging to the predicted student
        student_embeddings = [
            X_train[i]
            for i, student_id in enumerate(y_train)
            if student_id == predicted_id
        ]

        if not student_embeddings:
            continue

        # Find minimum distance to that student's embeddings
        distances = [
            np.linalg.norm(embedding - encoding)
            for embedding in student_embeddings
        ]

        best_match_score = min(distances)

        # Face recognition threshold
        resemblance_threshold = 0.6

        if best_match_score <= resemblance_threshold:
            detected_students[predicted_id] = True

    # Return actual number of detected faces
    return detected_students, all_students, len(encodings)
