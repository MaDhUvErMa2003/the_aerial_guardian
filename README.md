### Aerial Guardian – Drone-based Person Detection & Tracking

### Overview
This project focuses on building a simple and efficient system to detect and track people in drone footage. The main goal was to create something that can run in real-time even on limited hardware, similar to what would be required in an actual drone deployment scenario.

Instead of aiming for maximum accuracy, the focus was on maintaining a balance between speed, stability, and usability.

---

### Features

* Detects people in video using a lightweight YOLOv8 model
* Tracks multiple people and assigns unique IDs
* Shows movement trails to visualize motion over time
* Displays real-time FPS
* Supports processing multiple videos automatically
* Saves output videos without overwriting previous results

---

### Project Structure

botlab_project/
|
--data/
|--Contains input videos (converted from dataset or custom     videos)
|
|-- output/
  Stores processed output videos
|
|-- main.py
  Main script for detection and tracking

|--  convert.py
| Converts dataset image sequences into video

  requirements.txt
  README.md
  

### List Of Dependencies

README.md
Project documentation

---

### Setup

Install dependencies using:

pip install -r requirements.txt

---

### How to Run

Step 1 (optional): Convert dataset frames to video
python convert.py

Step 2: Run the main pipeline
python main.py

---

### Input

* Drone videos (VisDrone dataset or any custom video)
* Format: .mp4

---

### Output
Each processed video is saved in the output folder with the same name as the input file.

### The output includes:

* Bounding boxes around detected people
* Unique tracking IDs
* Movement trails
* FPS display

---

### Design Choices and Approach

For detection, I used YOLOv8n because it is lightweight and fast, which makes it suitable for real-time use.

For tracking, I relied on the built-in ByteTrack implementation. It helps maintain consistent IDs even when multiple people are present or moving quickly.

### To improve performance:

* Frames were resized to reduce computation
* Confidence threshold was adjusted for better detection of small objects
* Trajectory length was limited to keep the visualization clean

---

### Challenges and Handling

 Small objects in drone footage
→ Adjusted detection confidence and resolution

Camera motion
→ Used tracking to maintain identity across frames

Crowded scenes
→ ByteTrack helps reduce ID switching

Real-time requirement
→ Used a lightweight model and resized frames

---

### Performance

Tested on a standard laptop CPU

* Approx FPS: 8–15 FPS (depends on input video)
* Model size: very small (~20 MB)
* Runs without requiring a GPU

---

### Future Improvements

* Deploy on edge devices like Jetson Nano
* Optimize further using TensorRT
* Improve detection of very small objects
* Reduce ID switching in extreme crowd scenarios

---

### Key Takeaway

This project was designed with a practical mindset — focusing on real-time performance and simplicity rather than just accuracy.

---

Author
Madhubala 20223138
