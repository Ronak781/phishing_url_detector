import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
from features import extract_features

dataset = pd.read_csv("data.csv")

x = []
for u in dataset["url"]:
    x.append(extract_features(u))

y = dataset["label"]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(x_train, y_train)

pred = model.predict(x_test)
print("Accuracy:", accuracy_score(y_test, pred) * 100)

joblib.dump(model, "model.joblib")
print("Model saved successfully")
