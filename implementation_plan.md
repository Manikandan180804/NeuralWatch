# Implementation Plan - Fraud Detection System

## 1. Problem Definition
The goal is to detect fraudulent transactions (Anomaly Detection) where the dataset is highly imbalanced (e.g., < 1% fraud cases).

## 2. Methodology
### A. Data Generation (`dataset_generator.py`)
- Simulates PCA-transformed features (V1-V28) similar to the real-world Credit Card Fraud dataset.
- Injects signals into fraud cases (shifts in mean/scale) to allow the model to learn patterns.
- Ensures a 1% fraud rate to mimic real-world scarcity.

### B. Resilience to Imbalance (`model_training.py`)
- **Scaling**: Uses `StandardScaler` to normalize feature ranges.
- **Resampling**: Applies **SMOTE** to the training set to create synthetic minority examples, ensuring the model doesn't just "ignore" fraud.
- **Algorithm**: Uses **Random Forest** which is naturally robust to outliers and handles non-linear relationships well.

### C. Deployment (`backend.py` & `frontend/`)
- **API**: FastAPI provides a `/predict` endpoint that takes 28 features + amount.
- **UI**: A premium dashboard that allows manual input and displays a "Risk Score" with visual indicators.

## 3. Future Enhancements
- Integrate **Isolation Forest** for unsupervised anomaly detection.
- Add **SHAP** values to explain *why* a transaction was flagged as fraud.
- Implement **incremental learning** to adapt to new fraud patterns.
