from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Load the trained model
try:
    model = joblib.load('model.pkl')
except:
    model = None
    print("Error loading model.pkl. Make sure to run model.py first.")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model not loaded'}), 500

    try:
        # Get data from form
        # The frontend will send data matching the feature order
        data = request.form
        
        # Extract features in the correct order
        # age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal
        features = [
            float(data['age']),
            float(data['sex']),
            float(data['cp']),
            float(data['trestbps']),
            float(data['chol']),
            float(data['fbs']),
            float(data['restecg']),
            float(data['thalach']),
            float(data['exang']),
            float(data['oldpeak']),
            float(data['slope']),
            float(data['ca']),
            float(data['thal'])
        ]
        
        # Reshape for prediction
        features_array = np.array(features).reshape(1, -1)
        
        # Predict
        prediction = model.predict(features_array)[0]
        
        # Probability for more detailed result (optional, but good for UX)
        probability = model.predict_proba(features_array)[0][1] * 100
        
        return jsonify({
            'prediction': int(prediction),
            'probability': round(probability, 2)
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
