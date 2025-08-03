from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        sqft = float(request.form['sqft'])
        bedrooms = int(request.form['bedrooms'])
        bathrooms = int(request.form['bathrooms'])

        features = np.array([[sqft, bedrooms, bathrooms]])
        prediction = model.predict(features)

        return render_template('index.html', prediction=round(prediction[0], 2))
    except:
        return render_template('index.html', prediction="Invalid input")

if __name__ == "__main__":
    app.run(debug=True)
