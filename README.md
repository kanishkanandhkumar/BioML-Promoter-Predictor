# BIOai: Deep Learning for Genomics

This project implements a Deep Learning model (1D CNN) to identify E. coli gene promoter sequences from DNA.

## Dataset
**UCI E. coli Promoter Gene Sequences**
- 106 sequences
- 57 base pairs each
- Classes: Promoter (+) vs Non-Promoter (-)

## Project Structure
- `data/`: Contains raw `promoters.data` and processed `.npy` files.
- `src/`: Python scripts.
  - `download_data.py`: Downloads the dataset.
  - `process_data.py`: Encodes DNA sequences (One-Hot).
  - `model.py`: PyTorch DNA-CNN model definition.
  - `train.py`: Training script with evaluation and plotting.
  - `predict.py`: Inference script for new sequences.
- `models/`: Saved `best_model.pth` and `training_history.png`.

## Usage

### 1. Setup
Install requirements:
```bash
pip install -r requirements.txt
```

### 2. Pipeline
Run the full pipeline:
```bash
# Download
py src/download_data.py

# Process
py src/process_data.py

# Train
py src/train.py
```

### 3. Prediction
Test a sequence:
```bash
py src/predict.py "taaatgtgtataagttcgtgcgagttcaggcgagttcgatagtctcagagtcttgat"
```

## Results
The model achieves approximately **95% accuracy** on the test set.
Check `models/training_history.png` for the loss/accuracy curves.
