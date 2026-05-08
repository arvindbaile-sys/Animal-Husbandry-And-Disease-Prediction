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
```text
Animal-Husbandry-And-Disease-Prediction/
├── app.py                     # Main Flask application
├── disease_model.pkl          # Disease prediction model
├── milk_predictor_model.pkl   # Milk yield prediction model
├── migrate_db.py              # Database migration script (if any)
├── requirements.txt           # Python dependencies
├── static/                    # CSS, images, maps.zip (shed maps)
│   └── maps.zip               # Zipped images (uploaded to Kaggle)
├── templates/                 # HTML templates for Flask
├── instance/                  # SQLite database (e.g., site.db)
└── README.md
```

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
Index : -
<img width="1366" height="767" alt="screenshot1" src="https://github.com/user-attachments/assets/ca941875-9d6a-461d-a5d5-aed3656d7934" />
Select Animal : -
<img width="1366" height="761" alt="screenshot2" src="https://github.com/user-attachments/assets/7a79b062-3b58-44ea-9e77-342e727d8796" />
Dashboard : - 
<img width="1366" height="768" alt="screenshot3" src="https://github.com/user-attachments/assets/e5f87284-5061-4b30-ba99-cdca3a25cb3e" />
<img width="1366" height="768" alt="screenshot4" src="https://github.com/user-attachments/assets/b5bcedf1-4049-4ed0-8934-8550fbb0364a" />
Gotha maps : -
<img width="1366" height="768" alt="screenshot5" src="https://github.com/user-attachments/assets/c19aa3ee-404e-40ed-8e7f-6ccd499cbdef" />
khady : - 
<img width="1366" height="761" alt="screenshot6" src="https://github.com/user-attachments/assets/37a3a670-e2ea-4542-be5f-68cd27dc0d3c" />
Dudhvadh : -
<img width="1366" height="765" alt="screenshot7" src="https://github.com/user-attachments/assets/2114967c-9178-4702-8a01-c58a31f76e0e" />
nirikshyan : -
<img width="1366" height="766" alt="screenshot8" src="https://github.com/user-attachments/assets/2c78027b-2582-4963-9600-45c26584a1f5" />
dairy location : -
<img width="1366" height="763" alt="screenshot9" src="https://github.com/user-attachments/assets/02cd1f27-ad2b-46b6-9b15-35e66d9efea2" />
hospital location : -
<img width="1366" height="759" alt="screenshot10" src="https://github.com/user-attachments/assets/4222d81e-71bd-41e8-a5df-2502051ad6cc" />
Symtomps Prediction : -
<img width="1366" height="764" alt="screenshot11" src="https://github.com/user-attachments/assets/6563a61f-44a0-4273-b5f1-9f1fc5c3fcdd" />
Contact us : -
<img width="1366" height="766" alt="screenshot12" src="https://github.com/user-attachments/assets/d610a62e-0b3b-45a3-8051-d2bac8c98e37" />
History : -
<img width="1366" height="768" alt="screenshot13" src="https://github.com/user-attachments/assets/77e3c3fb-0ea7-49b1-bb73-c5ff4c903422" />
<img width="1362" height="768" alt="screenshot14" src="https://github.com/user-attachments/assets/d7462ea0-211a-43f4-b021-94cccf55941b" />
About : -
<img width="1366" height="768" alt="screenshot15" src="https://github.com/user-attachments/assets/dc633139-a475-4d0f-8f66-938b177c09c3" />



👨‍💻 Author : -
Arvind Baile 
[GitHub Profile](https://github.com/arvindbaile-sys)

📜 License
This project is licensed under the MIT License. Feel free to use and modify.
