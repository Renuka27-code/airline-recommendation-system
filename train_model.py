import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

df = pd.read_csv('airline_dataset.csv')
le_airline = LabelEncoder()
le_city = LabelEncoder()

# Encode Cities and Airlines
df['Source_Enc'] = le_city.fit_transform(df['Source'])
df['Dest_Enc'] = le_city.transform(df['Destination']) # Use same encoder for both
df['Airline_Label'] = le_airline.fit_transform(df['Airline'])

# Features now include Source (6) and Destination (7)
X = df[['Price', 'Duration_Min', 'Stops', 'Customer_Rating', 'Departure_Hour', 'Travel_Class', 'Seat_Type', 'Source_Enc', 'Dest_Enc']]
y = df['Airline_Label']

model = DecisionTreeClassifier(max_depth=10)
model.fit(X, y)

# Save everything
joblib.dump(model, 'airline_model.pkl')
joblib.dump(le_airline, 'label_encoder.pkl')
joblib.dump(le_city, 'city_encoder.pkl')
print("Model re-trained with Route logic!")