# Heart Disease Prediction System

A machine learning-powered web application that predicts the likelihood of heart disease based on medical parameters. Built with Flask, scikit-learn, and a responsive custom UI.

## Features
-   **Accurate Prediction**: Uses a Logistic Regression model trained on real medical data.
-   **User-Friendly Interface**: Clean, heart-health themed form for easy data entry.
-   **Instant Results**: Real-time analysis with risk assessment probabilities.
-   **Responsive Design**: Works on desktop and mobile devices.

## Requirements
-   Python 3.7+
-   pip (Python package installer)

## Installation & Setup

1.  **Clone/Download the repository** and navigate to the project folder:
    ```bash
    cd heart_app
    ```

2.  **Install dependencies**:
    ```bash
    pip install numpy pandas scikit-learn joblib flask
    ```

3.  **Train the Model**:
    This will process the `heart.csv` dataset and generate the `model.pkl` file used for predictions.
    ```bash
    python model.py
    ```

4.  **Run the Application**:
    Start the Flask web server.
    ```bash
    python app.py
    ```

5.  **Access the App**:
    Open your web browser and go to:
    [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Project Structure
-   `app.py`: Main Flask application file.
-   `model.py`: Script to train and save the machine learning model.
-   `heart.csv`: Dataset used for training.
-   `templates/index.html`: Main HTML interface.
-   `static/style.css`: Custom styling.
-   `static/script.js`: Frontend logic for API communication.

## Disclaimer
This application is for educational and demonstrative purposes only. It is **not** a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.
