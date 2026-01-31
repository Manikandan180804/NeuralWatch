document.addEventListener('DOMContentLoaded', () => {
    const featuresInputs = document.getElementById('features-inputs');
    const form = document.getElementById('prediction-form');
    const analyzeBtn = document.getElementById('analyze-btn');
    const resultDisplay = document.getElementById('result-display');
    const apiStatus = document.getElementById('api-status');

    // Create 28 V-feature inputs
    for (let i = 1; i <= 28; i++) {
        const input = document.createElement('input');
        input.type = 'number';
        input.step = '0.0001';
        input.placeholder = `V${i}`;
        input.id = `v${i}`;
        input.required = true;
        
        // Randomize initial values for demo
        input.value = (Math.random() * 2 - 1).toFixed(4);
        
        featuresInputs.appendChild(input);
    }

    // Check API health
    const checkHealth = async () => {
        try {
            const response = await fetch('http://localhost:8000/health');
            const data = await response.json();
            if (data.status === 'ok') {
                apiStatus.textContent = 'API: Online';
                apiStatus.classList.add('online');
            }
        } catch (e) {
            apiStatus.textContent = 'API: Offline (Start Backend)';
            apiStatus.classList.remove('online');
        }
    };

    checkHealth();
    setInterval(checkHealth, 10000);

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        analyzeBtn.disabled = true;
        analyzeBtn.textContent = 'Processing...';

        const amount = parseFloat(document.getElementById('amount').value);
        const v_features = [];
        for (let i = 1; i <= 28; i++) {
            v_features.push(parseFloat(document.getElementById(`v${i}`).value));
        }

        try {
            const response = await fetch('http://localhost:8000/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    amount,
                    v_features
                })
            });

            if (!response.ok) throw new Error('Prediction failed');

            const result = await response.json();
            displayResult(result);
        } catch (error) {
            alert('Error connecting to backend: ' + error.message);
        } finally {
            analyzeBtn.disabled = false;
            analyzeBtn.textContent = 'Analyze Transaction';
        }
    });

    function displayResult(result) {
        const prob = (result.fraud_probability * 100).toFixed(1);
        const isFraud = result.is_fraud;
        const color = isFraud ? '#ef4444' : '#22c55e';
        const verdict = isFraud ? 'FRAUD DETECTED' : 'SECURE';

        resultDisplay.innerHTML = `
            <div class="result-header">
                <h3>Analysis Result</h3>
                <p class="card-subtitle">AI-Driven Threat Evaluation</p>
            </div>
            
            <div class="risk-score-container">
                <div class="score-circle" style="--score-color: ${color}; --score-percent: ${prob}%"></div>
                <div class="score-text">${prob}%</div>
            </div>
            
            <p style="margin-bottom: 0.5rem; color: var(--text-muted)">Risk Probability</p>
            <div class="result-verdict ${isFraud ? 'verdict-fraud' : 'verdict-safe'}">
                ${verdict}
            </div>
            
            <div style="margin-top: 2rem; width: 100%; font-size: 0.9rem">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem">
                    <span>Confidence</span>
                    <span>${isFraud ? 'High' : 'Verified'}</span>
                </div>
                <div style="height: 4px; background: rgba(255,255,255,0.1); border-radius: 2px">
                    <div style="height: 100%; width: 92%; background: ${color}; border-radius: 2px"></div>
                </div>
            </div>
        `;
    }
});
