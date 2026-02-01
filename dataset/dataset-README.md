# Trash Image Classification Dataset

## Overview
This dataset is used for a trash image classification project aimed at supporting
automatic waste sorting systems using computer vision and deep learning.

The dataset is **based on the original TrashNet dataset** and has been **extended**
with additional images and a new class to improve real-world applicability.

---

## Original Dataset
- **Name**: TrashNet Dataset
- **Source**: Publicly available dataset for trash image classification
- **Classes**:
  - Cardboard
  - Glass
  - Metal
  - Paper
  - Plastic
  - Trash

TrashNet provides a foundational dataset for training image classification models
but has limitations in size and class diversity.

---

## Dataset Modifications
To enhance model robustness and suitability for real-time deployment, the dataset
has been modified as follows:

### 🔹 1. Data Augmentation (Manual Expansion)
- Additional images were added to **each original class**
- Images were collected from multiple sources to increase:
  - variation in lighting
  - background diversity
  - object orientation and scale

### 🔹 2. New Class: `none`
A new class named **`none`** was introduced to represent:
- no object present
- non-trash objects
- background-only frames

This class is crucial for:
- reducing false positives
- stabilizing real-time inference
- safe integration with hardware (Arduino-based actuators)

---

## Final Classes
The final dataset consists of **7 classes**:

| Class Name | Description |
|----------|------------|
| cardboard | Cardboard waste |
| glass | Glass waste |
| metal | Metal waste |
| paper | Paper waste |
| plastic | Plastic waste |
| trash | Other general waste |
| none | No trash / background / unknown object |

## Dataset Distribution

The figure below shows the distribution of images for each class in the training and validation sets.

![Dataset Distribution](dataset_distribution.jpeg)

## Disclaimer
This dataset is intended for **educational and research purposes only**.
The original TrashNet dataset credit belongs to its respective authors.