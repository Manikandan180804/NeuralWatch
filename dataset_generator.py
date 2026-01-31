import pandas as pd
import numpy as np
import os

def generate_fraud_data(n_samples=10000, fraud_rate=0.01):
    os.makedirs('data', exist_ok=True)
    
    n_fraud = int(n_samples * fraud_rate)
    n_legit = n_samples - n_fraud
    
    # Generate PCA-like features (V1-V28)
    v_features = np.random.randn(n_samples, 28)
    
    # Generate Time (sequential)
    time = np.linspace(0, 172792, n_samples)
    
    # Generate Amount (log-normal)
    amount = np.random.lognormal(mean=2, sigma=1.5, size=n_samples)
    
    # Labels
    labels = np.zeros(n_samples)
    fraud_indices = np.random.choice(n_samples, n_fraud, replace=False)
    labels[fraud_indices] = 1
    
    # Add some correlation/signal to fraud cases
    # For example, fraud cases might have higher 'Amount' or specific 'V' patterns
    v_features[fraud_indices, 0] += 2.0  # V1 shift
    v_features[fraud_indices, 11] -= 2.0 # V12 shift
    amount[fraud_indices] *= 1.5
    
    columns = ['Time'] + [f'V{i+1}' for i in range(28)] + ['Amount', 'Class']
    data = np.column_stack([time, v_features, amount, labels])
    
    df = pd.DataFrame(data, columns=columns)
    df.to_csv('data/creditcard.csv', index=False)
    print(f"Generated {n_samples} samples with {n_fraud} fraud cases ({fraud_rate*100}%).")

if __name__ == "__main__":
    generate_fraud_data()
