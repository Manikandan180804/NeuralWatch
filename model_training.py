import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, precision_recall_curve, auc
import joblib
import os
from imblearn.over_sampling import SMOTE

def train_fraud_model():
    # 1. Load data
    df = pd.read_csv('data/creditcard.csv')
    
    # 2. Features and Target
    X = df.drop(['Class', 'Time'], axis=1) # Time is often not useful for simple models
    y = df['Class']
    
    # 3. Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # 4. Scaling
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 5. Handle Imbalance with SMOTE
    print("Applying SMOTE...")
    smote = SMOTE(random_state=42)
    X_train_res, y_train_res = smote.fit_resample(X_train_scaled, y_train)
    
    # 6. Train Model
    print("Training RandomForest model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train_res, y_train_res)
    
    # 7. Evaluate
    y_pred = model.predict(X_test_scaled)
    y_probs = model.predict_proba(X_test_scaled)[:, 1]
    
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    
    precision, recall, thresholds = precision_recall_curve(y_test, y_probs)
    pr_auc = auc(recall, precision)
    print(f"\nPrecision-Recall AUC: {pr_auc:.4f}")
    
    # 8. Save Model and Scaler
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/fraud_model.joblib')
    joblib.dump(scaler, 'models/scaler.joblib')
    print("\nModel and Scaler saved in 'models/' directory.")

if __name__ == "__main__":
    train_fraud_model()
