

# 🔬 LiverVision AI

### YOLO-Based Liver Histopathology Abnormality Detection

LiverVision AI is an AI-powered web application developed using **YOLO and Streamlit** to detect abnormalities in liver histopathology images.

The application allows users to upload liver tissue images, identify potential abnormalities using a trained YOLO model, visualize detection results, and download the detected image.

---

## 📌 Project Overview

LiverVision AI uses a custom-trained YOLO object detection model to identify four types of liver histopathology abnormalities.

The application provides an interactive interface where users can upload an image and view the original image alongside the detected image with bounding boxes.

### 🎯 Objectives

- Detect abnormalities in liver histopathology images.
- Identify and localize abnormal regions using YOLO.
- Display detection results visually.
- Provide a simple and user-friendly interface.
- Allow users to download the detected image.

---

## 🧬 Abnormalities Detected

The application focuses on four liver histopathology abnormalities:

| Abnormality | Description |
|---|---|
| Ballooning | Swelling of liver cells, indicating cellular injury. |
| Fibrosis | Excess collagen deposition and scarring of liver tissue. |
| Inflammation | Clusters of immune cells in liver tissue. |
| Steatosis | Accumulation of fat droplets inside liver cells. |

---

## 🛠️ Technologies Used

- **Python** – Programming language.
- **YOLO (Ultralytics)** – Object detection model.
- **Streamlit** – Web application framework.
- **NumPy** – Numerical operations.
- **Pillow (PIL)** – Image processing.
- **OpenCV** – Image processing support.
- **Matplotlib** – Available for image visualization.

---

## 📂 Project Structure

```text
LiverVisionAI/
│
├── app.py
├── best.pt
├── requirements.txt
└── README.md
```

**File descriptions:**

- `app.py` – Main Streamlit application.
- `best.pt` – Trained YOLO model weights.
- `requirements.txt` – Required Python libraries.
- `README.md` – Project documentation.

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd LiverVisionAI
```

### 2. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

Install the required libraries:

```bash
pip install -r requirements.txt
```

### 4. Add the Trained Model

Place your trained YOLO model weights file named `best.pt` in the same directory as `app.py`.

### 5. Run the Application

Execute:

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

---

## 🚀 Application Features

### 1. Image Upload
- Upload liver histopathology images.
- Supports JPG, JPEG, and PNG formats.
- Displays the uploaded image for analysis.

### 2. YOLO-Based Detection
- Uses the trained `best.pt` model.
- Detects abnormalities in uploaded images.
- Provides adjustable confidence thresholds.
- Uses an image size of 640 pixels for inference.

### 3. Image Visualization
- Displays the original image.
- Displays the detected image with bounding boxes.
- Shows the detected abnormality labels.

### 4. Detection Summary
- Displays the total number of detections.
- Provides class-wise detection counts.
- Displays the highest confidence score for each detected class.

### 5. Download Results
- Download the detected image in PNG format.
- Save the results for further review.

### 6. User Interface
- Clean and interactive Streamlit interface.
- Light mode and night mode support.
- Illustrated abnormality cards.
- Adjustable model confidence.

---

## 🧠 Model Information

The application uses a trained YOLO object detection model.

| Parameter | Value |
|---|---|
| Model architecture | YOLO |
| Model weights | best.pt |
| Training epochs | 100 |
| Training image size | 640 |
| Detection task | Object Detection |
| Number of target classes | 4 |

*Note: Training details should be updated if your final model was trained using different settings.*

---

## 📋 Requirements

The project uses the following Python libraries:

```text
streamlit
ultralytics
opencv-python-headless
numpy
pandas
Pillow
matplotlib
```

---

## ⚠️ Disclaimer

LiverVision AI is developed for educational and research purposes only.

The application is not intended to replace professional medical advice, diagnosis, or treatment. Detection results should not be considered a confirmed medical diagnosis.

---

## 👩‍💻 About the Author

**Prathiba Nalla**  
*Aspiring Data Scientist*

Passionate about exploring Artificial Intelligence, Machine Learning, and Data Science to develop meaningful real-world solutions.

**Project:** LiverVision AI – YOLO-Based Liver Histopathology Abnormality Detection

Developed as an AI-based medical image analysis project using YOLO and Streamlit.

If you find this project useful, don't forget to Star ⭐ the repository!


