import cv2
import os

input_base = "sequences"
output_base = "data"

os.makedirs(output_base, exist_ok=True)

folders = sorted(os.listdir(input_base))

for folder in folders:
    folder_path = os.path.join(input_base, folder)

    if not os.path.isdir(folder_path):
        continue

    print(f"Converting {folder}...")

    images = sorted(os.listdir(folder_path))

    first_frame = cv2.imread(os.path.join(folder_path, images[0]))
    height, width, _ = first_frame.shape

    video_path = os.path.join(output_base, f"{folder}.mp4")

    video = cv2.VideoWriter(
        video_path,
        cv2.VideoWriter_fourcc(*'mp4v'),
        20,
        (width, height)
    )

    for img in images:
        img_path = os.path.join(folder_path, img)
        frame = cv2.imread(img_path)
        video.write(frame)

    video.release()

print(" All videos created in data folder!")