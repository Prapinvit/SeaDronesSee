
# Detecting People in Water from Drone Imagery
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25542742.svg)](https://doi.org/10.5281/zenodo.25542742)
## Project Information

- **Team:** Neural Duo
- **Project ID:** 36
- **Course:** Pattern Recognition
- **Phase:** Phase II - Technical Implementation
- **Members:**
  - Paphinwit Senamontree
  - Qumber Hasan

## Project Overview

This project focuses on detecting people in water from
drone imagery using a CNN-based object detection model.

Detecting swimmers from aerial images is challenging
because of small object sizes, water reflections, waves,
and varying lighting conditions.

The objective is to investigate how data augmentation
and transfer learning affect swimmer detection performance.

## Dataset

- Dataset: SeaDronesSee ODV2
- Format: YOLO
- Source: Roboflow Universe
- Dataset version: 11
- License: CC BY 4.0

The dataset contains five object classes:

1. Boat
2. Buoy
3. Jetski
4. Life-saving appliances
5. Swimmer

## Methodology

Three YOLOv8n models were trained and evaluated:

- **Model A:** Pretrained baseline model
- **Model B:** Pretrained model with data augmentation
- **Model C:** Model trained from scratch

Each model was trained for 10 epochs and evaluated
using the same held-out test dataset.

## Experimental Results

| Model | Precision | Recall | mAP50 | mAP50-95 |
|-------|-----------|--------|-------|----------|
| Model A | 39.37% | 31.23% | 29.15% | 14.20% |
| Model B | 48.30% | 36.01% | 37.01% | 18.69% |
| Model C | 26.55% | 20.59% | 16.85% | 7.07% |

Model B achieved the highest overall detection
performance among the three experimental models.

### Swimmer Detection Performance

| Model | Precision | Recall | AP50 | F1-score |
|-------|-----------|--------|------|----------|
| Model A | 31.29% | 43.74% | 26.69% | 36.48% |
| Model B | 61.50% | 48.38% | 42.47% | 54.16% |
| Model C | 17.95% | 28.56% | 12.09% | 22.04% |

## Front-End Application

The Streamlit application uses Model B to detect
swimmers in uploaded drone images.

### Features

- Drone image upload
- Automatic swimmer detection
- Adjustable confidence threshold
- Bounding box visualization
- Detected swimmer count
- Inference time measurement
- Downloadable detection results

## Repository Structure

    SeaDronesSee/
    ├── models/
    │   └── best.pt
    ├── app.py
    ├── requirements.txt
    ├── packages.txt
    └── README.md

## Technologies Used

- Python
- PyTorch
- Ultralytics YOLOv8
- Streamlit
- Pillow
- Kaggle
- GitHub

## Installation

Install the required Python libraries:

    pip install -r requirements.txt

Run the Streamlit application:

    streamlit run app.py

## Project Links

- Kaggle Notebook: Pending
- Streamlit Application: Pending
- Zenodo DOI: Pending

## Limitations

Detection performance may be affected by water
reflections, weather conditions, small object sizes,
and class imbalance.

None of the three models successfully detected
life-saving appliances during the reported evaluation.

This application is a research prototype and is not
intended for operational search-and-rescue decisions.

## Acknowledgements

We acknowledge the SeaDronesSee dataset creators,
Ultralytics, and the open-source community for providing
the resources used in this project.

## Authors

**Neural Duo**

- Paphinwit Senamontree
- Qumber Hasan
