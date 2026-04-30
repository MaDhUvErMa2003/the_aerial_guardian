import cv2
import time
import os
from ultralytics import YOLO
from collections import defaultdict

# ---------------- CONFIG ----------------
INPUT_FOLDER = "data"
OUTPUT_FOLDER = "output"
WIDTH, HEIGHT = 640, 360
CONFIDENCE = 0.25
# ----------------------------------------

# Creation of  output folder
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

model = YOLO("yolov8n.pt")

video_files = [f for f in os.listdir(INPUT_FOLDER) if f.endswith(".mp4")]

for video_file in video_files:

    print(f"\n🚀 Processing: {video_file}")

    input_path = os.path.join(INPUT_FOLDER, video_file)
    output_path = os.path.join(OUTPUT_FOLDER, video_file) 

    cap = cv2.VideoCapture(input_path)

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, 20.0, (WIDTH, HEIGHT))

    if not out.isOpened():
        print(f"❌ Error: VideoWriter failed for {video_file}")
        continue

    track_history = defaultdict(list)
    prev_time = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.resize(frame, (WIDTH, HEIGHT))

        results = model.track(frame, persist=True, classes=[0], conf=CONFIDENCE)

        current_time = time.time()
        fps = 1 / (current_time - prev_time + 1e-5)
        prev_time = current_time

        if results[0].boxes is not None:
            boxes = results[0].boxes.xywh.cpu()
            ids = results[0].boxes.id

            if ids is not None:
                ids = ids.cpu().numpy()

                for box, track_id in zip(boxes, ids):
                    x, y, w, h = box
                    track = track_history[track_id]

                    track.append((int(x), int(y)))
                    if len(track) > 15:
                        track.pop(0)

                    cv2.rectangle(frame,
                                  (int(x - w/2), int(y - h/2)),
                                  (int(x + w/2), int(y + h/2)),
                                  (0, 255, 0), 2)

                    cv2.putText(frame, f"ID {int(track_id)}",
                                (int(x), int(y - 10)),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                                (0, 255, 0), 2)

                    for i in range(1, len(track)):
                        cv2.line(frame, track[i-1], track[i], (0, 0, 255), 2)

        cv2.putText(frame, f"FPS: {int(fps)}",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                    (255, 0, 0), 2)

        out.write(frame)
        cv2.imshow(video_file, frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    out.release()
    cv2.destroyAllWindows()

    print(f"✅ Saved: {output_path}")

print("\n🎉 All videos processed successfully!")