import pickle

# Load trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Get input from user
hours = float(input("Study hours: "))
attendance = float(input("Attendance (%): "))
score = float(input("Previous score: "))

# Make prediction
result = model.predict([[hours, attendance, score]])

if result[0] == 1:
    print("Prediction: PASS ✅")
else:
    print("Prediction: FAIL ❌")
