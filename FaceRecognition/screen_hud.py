"""Local face masks. No source pixels, descriptors or names are returned to the page."""
import cv2
import numpy as np
import screenhud as hud


def detect(image):
    h, w = image.shape[:2]
    scale = min(1., 640 / max(w, h))
    if min(h, w) * scale < 32:
        return []
    if scale < 1:
        image = cv2.resize(image, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    detector.setInputSize((image.shape[1], image.shape[0]))
    _, faces = detector.detect(image)
    if faces is None:
        return []
    faces[:, :14] /= scale
    return faces


def descriptor(image, face):
    crop = recognizer.alignCrop(image, face)
    v = recognizer.feature(crop).flatten()
    return v / max(float(np.linalg.norm(v)), 1e-8)


def setup(settings):
    global detector, recognizer, targets, invalid, threshold
    cv2.setNumThreads(2)
    cv2.ocl.setUseOpenCL(False)
    detector = cv2.FaceDetectorYN.create(hud.resources["detector"], "", (320, 320), 0.76, 0.3, 1000)
    targets = []
    invalid = False
    threshold = settings["similarity"] / 100
    if hud.reference_images:
        recognizer = cv2.FaceRecognizerSF.create(hud.resources["recognizer"], "")
    for blob in hud.reference_images:
        image = cv2.imdecode(np.frombuffer(blob, np.uint8), cv2.IMREAD_COLOR)
        faces = [] if image is None else detect(image)
        if len(faces) != 1:
            invalid = True
        else:
            targets.append(descriptor(image, faces[0]))


def process(frame):
    if min(frame.width, frame.height) < max(32, max(frame.width, frame.height) / 20):
        return hud.page({"boxes": [], "warning": "small"})
    pixels = np.frombuffer(frame.data, np.uint8).reshape(frame.height, frame.width, 4)
    image = cv2.cvtColor(pixels, cv2.COLOR_BGRA2BGR)
    faces = detect(image)
    boxes = []
    # If the gallery is invalid or a crowded scene exceeds the matching budget,
    # obscure all detections and report the fallback in the HUD.
    warning = "invalid" if invalid else "crowd" if targets and len(faces) > 12 else None
    for face in faces:
        if targets and not warning:
            probe = descriptor(image, face)
            if max(float(probe @ known) for known in targets) < threshold:
                continue
        boxes.append([int(round(v)) for v in face[:4]])
    return hud.page({"boxes": boxes, "warning": warning}, ttl_ms=650)
