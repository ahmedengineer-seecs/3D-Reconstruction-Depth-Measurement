# 🐕 Multi-View 3D Reconstruction of a Dog  
### Classical Computer Vision Pipeline

---

## 📌 Project Overview

This project implements a **complete end-to-end classical computer vision pipeline** for reconstructing a **sparse 3D point cloud** of a real-world object (a dog) using **multi-view monocular images**.

Approximately ** 72 images** of the same object are captured from different viewpoints and processed using **feature-based geometric methods**. The project focuses on **multi-view geometry**, **camera motion estimation**, **triangulation**, and **bundle adjustment**, without employing any deep learning techniques.

The implementation is designed for **Google Colab**, making it **reproducible**, **portable**, and **academically rigorous**.

---

## 🎯 Objectives

- Understand and apply **multi-view geometry**
- Perform **robust feature detection and matching**
- Estimate **camera pose** using epipolar constraints
- Reconstruct a **sparse 3D representation** of an object
- Improve reconstruction quality using **segmentation and bundle adjustment**
- Visualize 3D structure using **3D scatter plots**

---

## 📂 Dataset

- **Type:** Custom multi-view dataset  
- **Object:** Dog  
- **Number of Images:** 72 
- **Image Format:** `.jpg` 
- **Capture Setup:**  
  - Fixed object, moving camera  
  - Gradual viewpoint changes  
  - Consistent lighting conditions  

### Dataset Structure
<img width="289" height="259" alt="image" src="https://github.com/user-attachments/assets/0d32f303-5d10-4379-919a-35f0c7a3e649" />

The dataset is loaded from **Google Drive**, allowing flexible path configuration in Google Colab.

---

## 🛠️ Technologies & Libraries

- **Python 3**
- **OpenCV (opencv-contrib-python)**
- **NumPy**
- **Matplotlib**
- **SciPy**
- **scikit-learn**
- **Open3D**
- **Google Colab**
- **Meshlab**

---

## 🔁 Pipeline Overview


---

## 🧠 Methodology (Step-by-Step)

### 1. Google Drive Integration
The dataset is accessed from Google Drive to ensure:
- Reproducibility
- Ease of data management
- Compatibility with Google Colab

---

### 2. Object Segmentation
**GrabCut segmentation** is applied to isolate the dog from the background.

**Purpose:**
- Remove background clutter
- Reduce incorrect feature matches
- Improve triangulation accuracy
- 
<img width="1003" height="587" alt="image" src="https://github.com/user-attachments/assets/bc050b6c-1ad9-48b4-8842-186b42940a28" />

---

### 3. Feature Detection
- **SIFT (Scale-Invariant Feature Transform)** is used.
- Provides robustness to scale, rotation, and illumination changes.
- Suitable for multi-view reconstruction.

---

### 4. Feature Matching
- Consecutive image pairs are matched.
- **Brute-Force matcher** with L2 norm is used.
- **Lowe’s ratio test** filters unreliable matches.

---

### 5. Camera Model & Intrinsics
- A **pinhole camera model** is assumed.
- Intrinsic parameters are approximated from image dimensions.
- This assumption is standard in academic reconstruction tasks.

---

### 6. Epipolar Geometry
- The **Essential Matrix** is estimated using RANSAC.
- Enforces geometric constraints between views.
- Rejects outlier correspondences.

---

### 7. Camera Pose Recovery
- Relative camera **rotation (R)** and **translation (t)** are recovered.
- Provides camera motion information required for triangulation.

---

### 8. Triangulation
- Matched 2D points are projected into 3D space.
- Produces a **sparse 3D point cloud**.
- Each point corresponds to a feature match.
---
### 9. Bundle Adjustment
A **local bundle adjustment** step refines:
- Camera poses
- 3D point locations

**Optimization Goal:**  
Minimize reprojection error using **Levenberg–Marquardt optimization**.
---
### 10. 3D Visualization
- The refined 3D points are visualized using a **3D scatter plot**.
- Depth variation is color-coded.
- The point cloud is centered and normalized for clarity.
- 
<img width="489" height="407" alt="image" src="https://github.com/user-attachments/assets/c854cb59-6325-49ec-b154-d8e4137676ac" />

---

## 📊 Results

- Successful **sparse 3D reconstruction** of the dog
- Improved geometric consistency after segmentation and bundle adjustment
- Clear depth variation visible in visualization

⚠️ The reconstruction is sparse by design.

---

## ⚠️ Limitations

- Monocular scale ambiguity
- Sparse reconstruction (no dense surface)
- Assumed camera intrinsics
- Texture-less regions yield fewer 3D points

These limitations are inherent to classical feature-based pipelines.

---

## 🌍 Applications

- Augmented Reality (AR)
- Robotics perception
- Object modeling
- Autonomous navigation
- 3D scene understanding

---

## ▶️ How to Run

1. Open the Google Colab notebook
2. Mount Google Drive
3. Set the dataset path
4. Run all cells sequentially

No additional configuration is required.

---

## 👤 Author

**Ahmed Hussain**  
Undergraduate Student  

---

## 📜 License

This project is intended for **academic and educational use only**.

