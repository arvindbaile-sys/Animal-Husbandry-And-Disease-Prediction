import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LinearRegression
import joblib

# Disease model (सिम्पल)
symptom_cols = ['fever','cough','bodypain','blister','diarrhea']
X_train = np.array([
    [1,1,1,0,0], [1,0,0,1,0], [0,0,1,0,0], [1,1,0,0,1], [0,0,0,0,1]
])
y_train = [0,1,2,3,4]
clf = DecisionTreeClassifier(max_depth=3, random_state=42)
clf.fit(X_train, y_train)
joblib.dump(clf, 'disease_model.pkl')

# Milk prediction model
X_milk = np.array([[2,5,8],[4,6,9],[1,8,7],[6,4,10],[3,7,8]])
y_milk = [12,8,15,5,10]
reg = LinearRegression()
reg.fit(X_milk, y_milk)
joblib.dump(reg, 'milk_predictor_model.pkl')

print("✅ मॉडेल्स तयार झाली.")