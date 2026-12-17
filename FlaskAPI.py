import os
import tempfile
import uuid
from flask import Flask, jsonify, request
from ultralytics import YOLO

app = Flask(__name__)

MODEL_PATH = os.getenv("YOLO_MODEL_PATH", "yolov8n_pest_model_v2_final.pt")
CONFIDENCE_THRESHOLD = float(os.getenv("YOLO_CONFIDENCE", "0.25"))

model = None
if os.path.exists(MODEL_PATH):
    model = YOLO(MODEL_PATH)
    print(f"[AI Service] Loaded YOLOv8 model from {MODEL_PATH}")
else:
    print(f"[AI Service] WARNING: Model file not found at {MODEL_PATH}")

# Class indices must match the order defined in data.yaml during training
CLASS_MAPPING = {
    0: "sau_cuon_la_nho",
    1: "ngai_buom_dem",
    2: "sau_duc_than_2_cham",
    3: "muoi_hanh",
    4: "ray_nau",
    5: "ray_lung_trang",
    6: "voi_voi_hai_lua",
    7: "ray_xanh_hai_lua",
}


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok" if model is not None else "model_missing",
        "model": MODEL_PATH,
    }), 200 if model is not None else 503


@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return "unknown", 503

    if "file" not in request.files:
        return "unknown", 400

    file = request.files["file"]
    if not file.filename:
        return "unknown", 400

    ext = os.path.splitext(file.filename)[1] or ".jpg"
    temp_filepath = os.path.join(tempfile.gettempdir(), f"pest_{uuid.uuid4().hex}{ext}")

    try:
        file.save(temp_filepath)
        results = model(temp_filepath, conf=CONFIDENCE_THRESHOLD)

        if len(results[0].boxes) > 0:
            top_box = results[0].boxes[0]
            class_id = int(top_box.cls[0].item())
            confidence = float(top_box.conf[0].item())
            predicted_slug = CLASS_MAPPING.get(class_id, "unknown")
            print(f"[AI Prediction] class_id={class_id} -> slug='{predicted_slug}' (conf={confidence:.2f})")
            return predicted_slug

        print("[AI Prediction] No pest detected.")
        return "unknown"
    except Exception as exc:
        print(f"[AI Error] {exc}")
        return "unknown", 500
    finally:
        if os.path.exists(temp_filepath):
            os.remove(temp_filepath)


if __name__ == "__main__":
    port = int(os.getenv("FLASK_PORT", "5000"))
    debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
