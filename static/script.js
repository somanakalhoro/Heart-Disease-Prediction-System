function predict(event) {
    event.preventDefault();

    const form = document.getElementById('prediction-form');
    const formData = new FormData(form);
    
    // UI Updates
    const submitBtn = document.getElementById('predict-btn');
    const resultContainer = document.getElementById('result-container');
    const loadingDiv = document.getElementById('loading');
    const resultContent = document.getElementById('result-content');

    submitBtn.disabled = true;
    submitBtn.style.opacity = '0.7';
    
    resultContainer.classList.remove('hidden');
    loadingDiv.classList.remove('hidden');
    resultContent.classList.add('hidden');

    // Scroll to result
    resultContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });

    fetch('/predict', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        setTimeout(() => { // Artifical delay for UX (feeling of "processing")
            loadingDiv.classList.add('hidden');
            resultContent.classList.remove('hidden');
            
            const resultTitle = document.getElementById('result-title');
            const resultMessage = document.getElementById('result-message');
            const resultIcon = document.getElementById('result-icon');
            
            if (data.prediction === 1) {
                // Heart Disease Predicited
                resultIcon.innerHTML = '<i class="fas fa-heart-broken"></i>';
                resultIcon.className = 'result-danger';
                resultTitle.innerText = "High Risk Detected";
                resultTitle.style.color = "var(--primary-color)";
                resultMessage.innerHTML = `The model predicts a high likelihood of heart disease.<br><strong>Confidence: ${data.probability}%</strong>`;
                resultContainer.style.backgroundColor = "#fff0f0";
                resultContainer.style.borderColor = "#ffcccc";
            } else {
                // No Heart Disease
                resultIcon.innerHTML = '<i class="fas fa-heart"></i>';
                resultIcon.className = 'result-healthy';
                resultTitle.innerText = "Low Risk Detected";
                resultTitle.style.color = "var(--success-color)";
                resultMessage.innerHTML = `The model predicts a low likelihood of heart disease.<br><strong>Confidence: ${(100 - data.probability).toFixed(2)}%</strong>`;
                resultContainer.style.backgroundColor = "#f0fff4";
                resultContainer.style.borderColor = "#c3e6cb";
            }
            
            submitBtn.disabled = false;
            submitBtn.style.opacity = '1';
        }, 800);
    })
    .catch(error => {
        console.error('Error:', error);
        loadingDiv.classList.add('hidden');
        resultContent.classList.remove('hidden');
        document.getElementById('result-title').innerText = "Error";
        document.getElementById('result-message').innerText = "Something went wrong. Please check your connection and try again.";
        submitBtn.disabled = false;
        submitBtn.style.opacity = '1';
    });
}

function resetForm() {
    document.getElementById('prediction-form').reset();
    document.getElementById('result-container').classList.add('hidden');
    window.scrollTo({ top: 0, behavior: 'smooth' });
}
