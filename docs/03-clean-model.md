# 03 — Clean ML Model

## 1. Objective

Create a clean machine learning model using TensorFlow to establish a trusted baseline for future adversarial attack experiments.

## 2. Environment

- OS: Windows 10 Pro 64-bit
- Python: 3.11.1
- TensorFlow: 2.22.0
- Execution: CPU

## 3. Model Architecture

- Input: 2 numerical features
- Hidden layer: 8 neurons (ReLU)
- Output: 1 neuron (Sigmoid)
- Optimizer: Adam
- Loss: Binary Crossentropy
- Epochs: 100

## 4. Implementation

Source code: `src/clean_model.py`

The model was trained using a small synthetic binary classification dataset.

## 5. Execution

```powershell
python clean_model.py
```

## 6. Results

- Model training completed successfully.
- Predictions generated successfully.
- Model saved as `clean_model.keras`.

## 7. Integrity Verification

SHA-256:

`C3808BD1916830805A29000A2859C3865B20B9BA64898E7EA9D0BB9DBE1A8E6F`

The baseline copy produced the same SHA-256 hash.

## 8. Limitations

This model is a controlled research baseline, not a production-ready classifier.

## 9. Next Step

Develop a controlled behavioral backdoor experiment and compare its predictions with the clean baseline.
