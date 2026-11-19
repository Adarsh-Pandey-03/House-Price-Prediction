🏡 House Price Prediction

A Machine Learning-based web application that predicts house prices based on property features. Built using React.js, FastAPI, and Random Forest Regression.

🚀 Features
Predict house prices based on property details.
Interactive React frontend.
FastAPI backend for predictions.
Random Forest Regression model.
Input validation and error handling.
🛠️ Technologies Used
Frontend: React.js, JavaScript, CSS
Backend: Python, FastAPI, Pandas
Machine Learning: Scikit-learn, Random Forest Regressor
📂 Project Structure
text
House-Price-Prediction/
│
├── API/
│   ├── data.csv
│   ├── House_data.csv
│   ├── ecplore.py
│   ├── train.py
│   ├── main.py
│   ├── model.pkl
│   └── requirements.txt
│
├── public/
├── src/
├── package.json
├── package-lock.json
├── index.html
├── vite.config.js
├── .gitignore
└── README.md

⚙️ Installation & Setup
1. Clone Repository
bash
git clone https://github.com/Adarsh-Pandey-03/House-Price-Prediction.git

cd House-Price-Prediction

2. Setup Backend
bash
cd API

pip install -r requirements.txt

3. Preprocess Dataset
bash
python ecplore.py

4. Train Machine Learning Model
bash
python train.py


This generates the trained model file model.pkl.

5. Run Backend
bash
uvicorn main:app --reload


Backend URL: http://127.0.0.1:8000

API Documentation: http://127.0.0.1:8000/docs

6. Run Frontend

Open a new terminal in the main project folder:

bash
npm install
npm run dev


Frontend URL: http://localhost:5173

📊 Prediction Features

The model uses six features:

Bedrooms
Bathrooms
Floors
Waterfront
View
Condition

Algorithm: Random Forest Regressor

Model Evaluation: MAE, MSE, RMSE, R² Score

🔗 API Endpoint

POST /predict

Example request:

json
{
  "bedrooms": 3,
  "bathrooms": 2,
  "floors": 2,
  "waterfront": 0,
  "view": 2,
  "condition": 4
}


Returns the predicted house price.

👨‍💻 Author

Adarsh Pandey

GitHub: Adarsh-Pandey-03

Project Repository: House-Price-Prediction

