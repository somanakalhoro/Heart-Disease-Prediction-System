import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

# Load the csv data
# Note: The csv file should be in the same directory
try:
    heart_data = pd.read_csv('heart.csv')
    
    # Preprocessing as per the notebook analysis
    # The csv in the notebook seems to have no headers initially but the provided view_file showed headers on line 2 (1-indexed view)
    # Line 1: ,HEART DISEASE DATA FROM NICVD SUKKUR,,,,,,,,,,,,
    # Line 2: age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal,target
    # So we need to skip the first row
    
    # Let's verify if we need to skip rows. The view_file output showed: 
    # 1: ,HEART DISEASE DATA FROM NICVD SUKKUR,,,,,,,,,,,,
    # 2: age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal,target
    # 3: 53,1,0,140,203,1,0,155,1,3.1,0,0,3,0
    
    # So we should skip row 0 (0-indexed) which corresponds to line 1.
    # Actually row 1 (line 2) is the header.
    
    # Let's read with header=1 (0-indexed) which skips row 0 and uses row 1 as header
    heart_data = pd.read_csv('heart.csv', header=1)
    
    # Check if 'target' is in columns, if not, something is wrong
    if 'target' not in heart_data.columns:
        # Fallback to reading without skipping if the file was modified or my assumption is wrong
        # But based on artifact, row 1 is garbage text, row 2 is header.
        pass

    # X and Y split
    X = heart_data.drop(columns='target', axis=1)
    Y = heart_data['target']
    
    # Convert all columns to numeric, coercing errors to NaN and then filling or dropping?
    # The dataset looks clean in the notebook, but let's be safe.
    X = X.apply(pd.to_numeric, errors='coerce')
    Y = pd.to_numeric(Y, errors='coerce')
    
    # Drop any rows with NaNs if any (notebook didn't seem to have issues)
    # heart_data.dropna(inplace=True) 
    
    # Train Test Split
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, stratify=Y, random_state=2)
    
    # Model Training
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, Y_train)
    
    # Evaluation
    X_train_prediction = model.predict(X_train)
    training_data_accuracy = accuracy_score(X_train_prediction, Y_train)
    print(f'Accuracy on Training data : {training_data_accuracy}')
    
    X_test_prediction = model.predict(X_test)
    test_data_accuracy = accuracy_score(X_test_prediction, Y_test)
    print(f'Accuracy on Test data : {test_data_accuracy}')
    
    # Save the model
    joblib.dump(model, 'model.pkl')
    print("Model saved as model.pkl")

except Exception as e:
    print(f"An error occurred: {e}")
