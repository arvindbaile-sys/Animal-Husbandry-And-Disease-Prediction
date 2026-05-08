# 🐄 Livestock Management & Disease Prediction System

## 📌 Project Description
This is a **Flask web application** developed for farmers. It consists of three main modules:
1. **Animal Shed / Barn Construction Maps** – Reference images for building livestock shelters.
2. **Animal Disease Prediction** – Machine learning model (`.pkl`) that predicts disease based on symptoms.
3. **Milk Yield Prediction** – Machine learning model that estimates milk production per animal.

This project was developed as part of a university curriculum.

## ✨ Features
- Display shed construction maps (images) for guidance.
- Select animal symptoms → get disease name and prevention tips.
- Predict milk yield (liters/day) for cows/buffaloes.
- User-friendly web interface (HTML/CSS, Jinja2 templates).

## 🛠️ Tech Stack
| Category       | Technology                          |
|----------------|-------------------------------------|
| Backend        | Python 3.9, Flask                   |
| Frontend       | HTML, CSS, Jinja2                   |
| Machine Learning | scikit-learn, pickle (`.pkl`)     |
| Database       | SQLite (inside `instance/` folder)  |
| Data Handling  | Pandas, NumPy                       |

## 📂 Project Structure
Animal-Husbandry-And-Disease-Prediction/
├── app.py # Main Flask application
├── disease_model.pkl # Disease prediction model
├── milk_predictor_model.pkl # Milk yield prediction model
├── migrate_db.py # Database migration script (if any)
├── requirements.txt # Python dependencies
├── static/ # CSS, images, maps.zip (shed maps)
│ └── maps.zip # Zipped images (uploaded to Kaggle)
├── templates/ # HTML templates for Flask
├── instance/ # SQLite database (e.g., site.db)
└── README.md

text

> **Note:** The `maps.zip` file (shed construction images) is hosted on **Kaggle** – see link below.

## 🗺️ Dataset (Shed Construction Maps)
All maps used in this project are available in the following Kaggle dataset:  
👉 [Animal-Shed-Construction-Map-Images](https://www.kaggle.com/datasets/arvindbaile-sys/Animal-shed-construction-map-images)  
*(Replace with your actual Kaggle dataset URL)*

## 🚀 How to Run
1. Make sure **Python 3.9+** is installed.
2. Clone or download this repository:
   ```bash
   git clone https://github.com/arvindbaile-sys/Animal-Husbandry-And-Disease-Prediction.git
   cd Animal-Husbandry-And-Disease-Prediction
Install required libraries:

bash
pip install -r requirements.txt
(Optional) Download maps.zip from Kaggle and place it inside the static/ folder.

Run the Flask app:

bash
python app.py
Open your browser and go to http://127.0.0.1:5000

📸 Screenshots
Add screenshots of your web app here.
Example (if you have static/screenshot1.png):
https://static/screenshot1.png

👨‍💻 Author
Arvind Baile 
GitHub Profile

📜 License
This project is licensed under the MIT License. Feel free to use and modify.