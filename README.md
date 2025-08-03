🏡 House Price Predictor

🎯 Project overview

⚙️ Features

🏗️ Tech stack

📁 Project structure

🔧 Installation and setup

🧠 How the ML model works

🌐 Running the app

🖼️ UI/UX design notes

🚀 Future enhancements

📄 License

🏠 House Price Predictor
A complete machine learning web application that predicts house prices based on square footage, number of bedrooms, and number of bathrooms. The project is powered by a Linear Regression model using scikit-learn, with a visually appealing, modern frontend designed using HTML5, CSS3, and Flask.

🎯 Objective
To build a user-friendly web interface where users can input basic property details and get an instant price prediction for a house using a trained machine learning model.

✨ Features
✅ Predict house prices using:

Square footage

Number of bedrooms

Number of bathrooms

✅ Clean and modern UI with background image

✅ Responsive design (mobile & desktop friendly)

✅ Linear Regression ML model

✅ Real-time results

✅ Minimal dependencies for easy setup

🧰 Tech Stack
Layer	Tool/Library
Language	Python 3
Framework	Flask
ML Library	scikit-learn, pandas
Frontend	HTML5, CSS3
Model Format	Pickle (.pkl)

📁 Project Structure
graphql
Copy
Edit
house_price_predictor/
├── app.py               # Flask server application
├── model.py             # ML training script (Linear Regression)
├── data.csv             # Dataset with house features
├── model.pkl            # Saved trained model
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html       # Main frontend HTML file
└── static/
    └── style.css        # Custom CSS with background and styling
🧠 Dataset
The model is trained on data.csv, which contains rows like:

csv
Copy
Edit
SquareFeet,Bedrooms,Bathrooms,Price
1500,3,2,400000
1800,4,3,500000
2400,4,2,600000
3000,5,4,850000
...
You can generate your own synthetic dataset or use a publicly available housing dataset from sources like Kaggle.

🧪 Machine Learning Workflow
Load the dataset using pandas

Select features: SquareFeet, Bedrooms, Bathrooms

Define target: Price

Train a Linear Regression model

Save the trained model to model.pkl using pickle

Load and use the model in the Flask app to make predictions on user input

🛠️ Installation & Setup
Step 1: Clone the repo or download manually
bash
Copy
Edit
git clone https://github.com/yourname/house-price-predictor.git
cd house-price-predictor
Step 2: Create a virtual environment (optional but recommended)
bash
Copy
Edit
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
Step 3: Install dependencies
bash
Copy
Edit
pip install -r requirements.txt
Step 4: Train the model
bash
Copy
Edit
python model.py
This will create model.pkl from the dataset.

🌐 Run the App
bash
Copy
Edit
python app.py
Then open your browser and go to:

cpp
Copy
Edit
http://127.0.0.1:5000
🖼️ UI Design Notes
Background: Elegant real-estate image with dark overlay for readability

Container: Centered card with shadow and translucent background

Inputs: Styled with focus glow and soft radius

Predict Button: Blue with hover transition

Result: Highlighted in a success-green card

Font: 'Segoe UI', Tahoma, Geneva, Verdana for clarity and modern appeal

Example snippet from style.css:

css
Copy
Edit
.container {
    max-width: 480px;
    margin: 60px auto;
    padding: 30px;
    background: rgba(255, 255, 255, 0.95);
    border-radius: 16px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.2);
}
🚀 Future Improvements
 Add location-based pricing support (e.g., city or ZIP code)

 Add more features: year built, garage, lot size, etc.

 Save input history

 Deploy app using Render, Vercel, or Heroku

 Add charts and prediction confidence