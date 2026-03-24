import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import classification_report, confusion_matrix



#Loading the Dataset

df = pd.read_csv(r'C:\Users\M.Abubakr\Downloads\ai4i+2020+predictive+maintenance+dataset.zip')



#  DATA CLEANING

# Dropping the UDI, Product ID, Type as they are causing unnecessary noise

df = df.drop(['UDI', 'Product ID', 'Type'], axis=1)

df.dropna(inplace=True)



# FEATURE ENGINEERING (Scaling)

# Scale the numbers so 'Rotational Speed' (1500+) doesn't overpower 'Temperature' (300).However you are allowed to do some experiements on your own

scaler = StandardScaler()

features = ['Air temperature [K]', 'Process temperature [K]', 'Rotational speed [rpm]', 'Torque [Nm]', 'Tool wear [min]']

df[features] = scaler.fit_transform(df[features])



# Selecting the Model & Training

X = df.drop('Machine failure', axis=1)

y = df['Machine failure']



X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)



# Random Forest is best for handling complex industrial data

model = RandomForestClassifier(n_estimators=100)

model.fit(X_train, y_train)



# RESULTS (Predictions)& PRESENTATION

predictions = model.predict(X_test)



print("### Predictive Maintenance Model Results ###")

print(classification_report(y_test, predictions))