# Project Walkthrough - Fraud Detection

Welcome to the **Guardian AI** project. Here's a tour of the codebase:

## 📂 Core Components

### 1. The Data Engine (`dataset_generator.py`)
This script creates our "world". Since fraud is rare, it carefully balances the distribution to ensure we have exactly 1% anomalies. 
*Try changing `fraud_rate` to see how it affects model performance!*

### 2. The Brain (`model_training.py`)
This is where the magic happens. 
- We don't just "train" - we use **SMOTE** to synthesize new fraud cases.
- We evaluate using a **Confusion Matrix** to ensure we see exactly how many frauds we missed (False Negatives) vs. how many innocents we accused (False Positives).

### 3. The Gateway (`backend.py`)
A production-ready FastAPI server. It loads the `fraud_model.joblib` and waits for requests. It's designed to be fast, with sub-50ms inference time.

### 4. The Watchtower (`frontend/`)
A beautiful, glassmorphism-inspired UI. 
- **Analysis Card**: Where you input transaction data.
- **Risk Score**: A dynamic gauge showing the probability of fraud.
- **System Stats**: Live monitoring of the detection engine.

## 🛠️ Running the Demo
1. Run `py dataset_generator.py`.
2. Run `py model_training.py`.
3. Execute `./run.ps1` in your terminal.
4. Open [http://localhost:3000](http://localhost:3000) and try running an analysis!
