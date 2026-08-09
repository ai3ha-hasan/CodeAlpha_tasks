from ultralytics import YOLO

# Load a pre-trained YOLO nano model (lightweight and fast for laptops)
model = YOLO("yolov8n.pt")

# Run tracking on your webcam (source=0)
# It will automatically detect objects and track them with IDs
results = model.track(source="https://ultralytics.com/images/bus.jpg", show=True)