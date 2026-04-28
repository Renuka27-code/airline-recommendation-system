import pandas as pd
import numpy as np

n_records = 10000
airlines = ['IndiGo', 'Air India', 'SpiceJet', 'Vistara', 'AirAsia']
cities = ['Delhi', 'Mumbai', 'Bangalore', 'Hyderabad', 'Chennai', 'Kolkata']

data = {
    'Source': np.random.choice(cities, n_records),
    'Destination': np.random.choice(cities, n_records),
    'Price': np.random.randint(2000, 15000, n_records),
    'Duration_Min': np.random.randint(60, 300, n_records),
    'Stops': np.random.randint(0, 3, n_records),
    'Customer_Rating': np.around(np.random.uniform(1, 5, n_records), 1),
    'Departure_Hour': np.random.randint(0, 24, n_records),
    'Travel_Class': np.random.choice([0, 1], n_records),
    'Seat_Type': np.random.choice([0, 1, 2], n_records),
    'Airline': np.random.choice(airlines, n_records)
}

df = pd.DataFrame(data)
# Ensure Source and Destination aren't the same city
df = df[df['Source'] != df['Destination']]
df.to_csv('airline_dataset.csv', index=False)
print("Dataset updated with From/To locations!")