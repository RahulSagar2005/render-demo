import pickle
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

# Load model
model = pickle.load(open("model.pkl", "rb"))

app = Flask(__name__, static_folder='.')
CORS(app)  # Enable CORS for frontend access

# Route to serve index.html
@app.route('/')
def home():
    return send_from_directory('.', 'index.html')  # Serve from current directory

# API endpoint for prediction
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    cgpa = float(data['cgpa'])
    iq = float(data['iq'])
    prediction = model.predict([[cgpa, iq]])
    result = "Placed" if prediction[0] == 1 else "Not Placed"
    return jsonify({"result": result})

if __name__ == '__main__':
    app.run(debug=True)
