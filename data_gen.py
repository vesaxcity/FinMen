import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

def generate_data(num_rows=500):
    fake = Faker()
    data = []
    
    # Chaos elements: Make these appear frequently
    frequent_merchants = ['Starbucks', 'Netflix', 'Amazon', 'Uber', 'Spotify', 'Whole Foods', 'Target']
    
    # Date range: Last 3 months
    end_date = datetime.now()
    start_date = end_date - timedelta(days=90)
    
    for _ in range(num_rows):
        # Weighted choice for description to ensure chaos elements appear often
        if random.random() < 0.6: # 60% chance of being a common merchant
            description = random.choice(frequent_merchants)
        else:
            description = fake.company()
            
        # Amount logic based on merchant for realism
        if description in ['Starbucks', 'Spotify', 'Netflix']:
            amount = round(random.uniform(5.0, 25.0), 2)
            txn_type = 'Debit'
        elif description in ['Whole Foods', 'Target', 'Amazon']:
             amount = round(random.uniform(30.0, 200.0), 2)
             txn_type = 'Debit'
        elif description == 'Uber':
             amount = round(random.uniform(15.0, 50.0), 2)
             txn_type = 'Debit'
        else:
            amount = round(random.uniform(10.0, 500.0), 2)
            txn_type = random.choice(['Debit', 'Debit', 'Debit', 'Credit']) # Mostly debits
            
        # Random date within range
        date = fake.date_between(start_date=start_date, end_date=end_date)
        
        data.append({
            'Date': date,
            'Transaction_Description': description,
            'Amount': amount,
            'Type': txn_type
        })
        
    df = pd.DataFrame(data)
    
    # Save to CSV
    output_file = 'raw_transactions.csv'
    df.to_csv(output_file, index=False)
    return len(df)

if __name__ == "__main__":
    count = generate_data(500)
    print(f"Data Generated Successfully: [{count}] rows.")
