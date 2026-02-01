# Trash Image Classification using CNN


## Overview
This project focuses on classifying different types of trash images using Convolutional Neural Networks (CNN). The model is trained on a labeled trash image dataset to support automatic waste sorting applications.


## Dataset
- Modified trashnet dataset
- Multiple waste categories (e.g., plastic, paper, metal, glass, etc.)


## Methodology
- Image preprocessing and augmentation
- CNN-based image classification
- Transfer learning with pretrained backbone


## Model
- Convolutional Neural Network (CNN)
- Mixed precision training (optional)
- Learning rate scheduling


## Results
The trained model is able to distinguish between different trash categories and shows promising performance for automated waste classification tasks.


In addition to offline evaluation, the model is also deployed for **real-time inference** using a webcam and integrated with an **Arduino-based actuator system**.


## Real-Time Inference & Hardware Integration
This project includes a real-time inference pipeline that:
- Captures live video stream from a webcam
- Performs on-the-fly image classification using a trained CNN model
- Sends classification results to an Arduino via serial communication


### Key Components
- **predict.py**: Python script for real-time image classification and serial communication
- **Arduino**: Receives class signals to control external hardware (e.g., servo, led)


### Class Mapping (Example)
| Trash Class | Serial Signal |
|------------|---------------|
| Cardboard | a |
| Glass | b |
| Metal | c |
| Paper | d |
| Plastic | e |
| Trash | f |
| None | n |


### Real-Time Features
- Confidence thresholding to reduce false triggers
- Frame-rate (FPS) monitoring
- Inference time measurement (ms)
- Debounce delay for serial communication stability