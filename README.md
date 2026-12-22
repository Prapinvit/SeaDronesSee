

# Detecting People in Water from Drone Imagery

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25542742.svg)](https://doi.org/10.5281/zenodo.25542742)
[![License](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](LICENSE)

## Project Information

- **Team:** Neural Duo
- **Project ID:** 36
- **Course:** Pattern Recognition
- **Phase:** Phase II - Proposal and Code Implementation
- **University:** University of Europe for Applied Sciences
- **Authors:**
  - Paphinwit Senamontree
  - Qumber Hasan

## Project Overview

This project investigates the detection of people in water from drone imagery using YOLOv8n, a lightweight CNN-based object detection model.

Detecting swimmers from aerial images is challenging due to small object sizes, water reflections, waves, and varying lighting conditions.

The objective is to investigate how data augmentation and transfer learning affect swimmer detection performance.

## Dataset

- **Dataset:** SeaDronesSee ODV2
- **Source:** Roboflow Universe
- **Version:** 11
- **Format:** YOLO
- **Image type:** RGB drone imagery
- **Dataset export license:** CC BY 4.0

Dataset links:

- [Official SeaDronesSee Website](https://seadronessee.cs.uni-tuebingen.de/)
- [Roboflow Dataset Version 11](https://universe.roboflow.com/ntnu-2wibj/seadronessee-odv2/dataset/11)

### Dataset Distribution

| Split | Number of Images |
|---|---:|
| Training | 21,283 |
| Validation | 6,874 |
| Test | 3,279 |
| Total | 31,436 |

Due to computational constraints, 25% of the training dataset (5,321 images) was used for the experiments.

### Object Classes

1. Boat
2. Buoy
3. Jetski
4. Life-saving appliances
5. Swimmer

![Dataset Distribution](results/dataset_distribution.png)

![Class Distribution](results/class_distribution.png)

## Research Questions

- **RQ1:** How does data augmentation affect swimmer detection performance?
- **RQ2:** How does transfer learning affect YOLOv8n performance compared with training from scratch?
- **RQ3:** What detection limitations remain in challenging drone imagery?

## Methodology

Three YOLOv8n models were trained and evaluated.

| Model | Pretrained Weights | Online Augmentation |
|---|---|---|
| Model A - Baseline | Yes | No |
| Model B - Augmented | Yes | Yes |
| Model C - Scratch | No | No |

### Training Configuration

| Parameter | Value |
|---|---|
| Architecture | YOLOv8n |
| Epochs | 10 |
| Image Size | 640 × 640 |
| Batch Size | 16 |
| Optimizer | AdamW |
| Learning Rate | 0.001 |
| Random Seed | 42 |
| Training Fraction | 25% |
| GPU | NVIDIA Tesla T4 |
| Framework | PyTorch |

All three models were evaluated using the same held-out test dataset.

## Experimental Results

| Model | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|
| Model A | 39.37% | 31.23% | 29.15% | 14.20% |
| **Model B** | **48.30%** | **36.01%** | **37.01%** | **18.69%** |
| Model C | 26.55% | 20.59% | 16.85% | 7.07% |

![Model Comparison](results/model_comparison.png)

### Swimmer Detection Performance

| Model | Precision | Recall | AP50 | F1-score |
|---|---:|---:|---:|---:|
| Model A | 31.29% | 43.74% | 26.69% | 36.48% |
| **Model B** | **61.50%** | **48.38%** | **42.47%** | **54.16%** |
| Model C | 17.95% | 28.56% | 12.09% | 22.04% |

![Swimmer Comparison](results/swimmer_comparison.png)

Model B achieved the best overall detection performance. Data augmentation improved swimmer AP50 by 15.78 percentage points compared with the pretrained baseline.

These results support the research hypotheses within the limited training configuration.

## Prediction Examples

![Prediction Examples](results/prediction_examples.png)

## Confusion Matrix

### Model B - Augmented

![Confusion Matrix](results/confusion_matrices/model_b_augmented.png)

## Training Curves

![Training Box Loss](results/training_curves/training_box_loss.png)

![Validation mAP50](results/training_curves/map50.png)

Additional figures and evaluation tables are available in the results directory.

## Front-End Application

The Streamlit application uses the trained Model B checkpoint to detect swimmers in uploaded drone images.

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
    ├── notebooks/
    │   └── seadronessee-person-in-water-detection.ipynb
    ├── results/
    │   ├── confusion_matrices/
    │   ├── training_curves/
    │   ├── figures and CSV files
    │   └── README.md
    ├── app.py
    ├── requirements.txt
    ├── packages.txt
    ├── LICENSE
    └── README.md

## Technologies Used

- Python
- PyTorch
- Ultralytics YOLOv8
- Streamlit
- Pillow
- Matplotlib
- Pandas
- Kaggle
- GitHub
- Zenodo

## Installation

Clone the repository:

    git clone https://github.com/Prapinvit/SeaDronesSee.git
    cd SeaDronesSee

Install the required Python libraries:

    pip install -r requirements.txt

Run the Streamlit application:

    streamlit run app.py

## Reproducing the Experiments

Open the notebook in the notebooks directory.

1. Import the notebook into Kaggle.
2. Attach the SeaDronesSee ODV2 dataset in YOLO format.
3. Enable GPU acceleration and Internet access.
4. Execute the notebook cells in order.

Training results, evaluation metrics, and figures are saved in the notebook.

## Project Links

- [GitHub Repository](https://github.com/Prapinvit/SeaDronesSee)
- [Training Notebook (GitHub)](notebooks/seadronessee-person-in-water-detection.ipynb)
- [Kaggle Notebook](https://www.kaggle.com/code/prapinvitsanamontre/seadronessee-person-in-water-detection)
- [Live Streamlit Application](https://seadronesee-neural-duo.streamlit.app/)
- [Zenodo DOI](https://doi.org/10.5281/zenodo.25542742)
- [Release v1.0.0](https://github.com/Prapinvit/SeaDronesSee/releases/tag/v1.0.0)

## Limitations

Detection performance may be affected by water reflections, small object sizes, lighting conditions, and class imbalance.

The experiments used only 25% of the training dataset and 10 training epochs.

None of the three models successfully detected life-saving appliances under the reported evaluation conditions.

Further experiments are required to establish generalization and operational reliability.

This application is a research prototype and is not intended for operational search-and-rescue decisions.

## License

The project is released under the GNU Affero General Public License v3.0 (AGPL-3.0).

The dataset is not included in this repository. Users must follow its original licensing and attribution requirements.

## Acknowledgements

We acknowledge the SeaDronesSee dataset creators, Roboflow, Ultralytics, and the open-source community for providing the resources used in this project.

## Authors

**Neural Duo**

- Paphinwit Senamontree
- Qumber Hasan

MSc Software Engineering  
University of Europe for Applied Sciences

## Authors

**Neural Duo**

- Paphinwit Senamontree
- Qumber Hasan
