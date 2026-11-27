from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load the trained ML model
with open('model.pkl', 'rb') as file:
    model = pickle.load(file)

def extract_features(password):
    length = len(password)
    uppercase = sum(1 for c in password if c.isupper())
    lowercase = sum(1 for c in password if c.islower())
    digits = sum(1 for c in password if c.isdigit())
    special = sum(1 for c in password if not c.isalnum())
    return np.array([[length, uppercase, lowercase, digits, special]])

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction_label = None
    password_entered = ""
    features_info = None

    if request.method == 'POST':
        password_entered = request.form.get('password', '')
        if password_entered:
            features = extract_features(password_entered)
            pred_class = model.predict(features)[0]
            
            label_map = {0: 'Weak', 1: 'Medium', 2: 'Strong'}
            prediction_label = label_map.get(pred_class, 'Unknown')
            
            features_info = {
                'length': features[0][0],
                'uppercase': features[0][1],
                'lowercase': features[0][2],
                'digits': features[0][3],
                'special': features[0][4]
            }

    return render_template(
        'index.html',
        prediction=prediction_label,
        password=password_entered,
        features=features_info
    )

if __name__ == '__main__':
    app.run(debug=True)
