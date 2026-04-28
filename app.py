from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import joblib
import mysql.connector

app = Flask(__name__)
CORS(app)

# 1. Load the AI Model and Encoders
try:
    model = joblib.load('airline_model.pkl')
    le_airline = joblib.load('label_encoder.pkl')
    # We use the same city names from our frontend mapping
    cities = ['Delhi', 'Mumbai', 'Bangalore', 'Hyderabad', 'Chennai', 'Kolkata']
except Exception as e:
    print(f"Error loading models: {e}. Did you run train_model.py?")

# 2. Database Connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="airline_system",
        port=3307  
    )

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():             #shows best airline
    data = request.json
    try:
        # Prepare 9 features for the Decision Tree
        # [Price, Duration, Stops, Rating, Hour, Class, Seat, Source, Destination]
        features = [
            float(data['price']), 
            float(data['duration']), 
            float(data['stops']),
            float(data['rating']), 
            float(data['hour']), 
            float(data['travelClass']), 
            float(data['seatType']),
            float(data['source']),      # From city index
            float(data['destination'])   # To city index
        ]
        
        # Predict the Airline
        prediction_id = model.predict([features])[0]
        airline_name = le_airline.inverse_transform([prediction_id])[0]
        
        # Logic for explanation
        src_city = cities[int(data['source'])]
        dst_city = cities[int(data['destination'])]
        
        explanation = (f"For your journey from {src_city} to {dst_city}, {airline_name} is the top match. "
                       f"It respects your ₹{data['price']} budget and class preferences.")

        return jsonify({
            'airline': airline_name,
            'explanation': explanation
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/feedback', methods=['POST'])
def feedback():
    data = request.json
    try:
        db = get_db_connection()
        cursor = db.cursor()
        sql = "INSERT INTO feedback (user_name, recommended_airline, user_rating, comments) VALUES (%s, %s, %s, %s)"
        values = ("Guest User", data['airline'], data['rating'], "Route-based search verified")
        cursor.execute(sql, values)
        db.commit()
        cursor.close()
        db.close()
        return jsonify({'message': 'Feedback successfully saved to MySQL!'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)