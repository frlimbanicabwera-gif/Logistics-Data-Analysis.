import pandas as pd
import random
from datetime import datetime, timedelta

# 1. Setup our warehouse parameters
pickers = ['Limbani', 'Sarah', 'John', 'Elena']
locations = ['Aisle 1', 'Aisle 2', 'Chilled', 'Produce']

data = []

# 2. Generate 1,000 rows of mock picking transactions
for i in range(1000):
    # Simulate a time during a standard shift
    timestamp = datetime(2026, 3, 1) + timedelta(minutes=random.randint(0, 500))
    quantity = random.randint(1, 50)
   
    # Simulate picking errors (roughly a 2% chance of an error)
    error_flag = 1 if random.random() < 0.02 else 0
   
    # Append the row to our data list
    data.append([i+100, random.choice(pickers), timestamp, random.choice(locations), quantity, error_flag])

# 3. Convert the list into a Pandas DataFrame and save it as a CSV
df = pd.DataFrame(data, columns=['OrderID', 'PickerName', 'Timestamp', 'Zone', 'Quantity', 'ErrorFlag'])
df.to_csv('aldi_picking_data.csv', index=False)

print("Dataset 'aldi_picking_data.csv' created successfully!")
