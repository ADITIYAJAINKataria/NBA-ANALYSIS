from ultralytics import YOLO

model=YOLO("yolov8x")

results = model.predict("input_videos/vidoe_1.mp4", save=True)

