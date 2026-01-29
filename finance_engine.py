import pandas as pd
import datetime

class FinanceAnalyzer:
    def __init__(self, csv_path):
        self.csv_path = csv_path
        self.df = pd.read_csv(csv_path)

    def clean_data(self):
        """Convert dates to datetime objects and handle missing values."""
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        self.df.dropna(inplace=True)
        return self.df

    def categorize_spend(self):
        """Categorize spending based on keywords."""
        def get_category(description):
            desc_lower = description.lower()
            if 'starbucks' in desc_lower:
                return 'Coffee'
            elif any(x in desc_lower for x in ['netflix', 'spotify']):
                return 'Entertainment'
            elif any(x in desc_lower for x in ['whole foods', 'target', 'amazon']):
                return 'Shopping'
            elif 'uber' in desc_lower:
                return 'Transport'
            else:
                return 'Other'

        self.df['Category'] = self.df['Transaction_Description'].apply(get_category)
        return self.df

    def get_monthly_burn(self):
        """Return a DataFrame grouped by Month summing the 'Amount'."""
        # Ensure date is datetime
        if not pd.api.types.is_datetime64_any_dtype(self.df['Date']):
             self.df['Date'] = pd.to_datetime(self.df['Date'])
        
        # Create a month column for grouping (e.g., '2023-10')
        self.df['Month'] = self.df['Date'].dt.to_period('M')
        
        monthly_burn = self.df.groupby('Month')['Amount'].sum().reset_index()
        monthly_burn['Month'] = monthly_burn['Month'].astype(str) # Convert for easier reading/plotting
        return monthly_burn

if __name__ == "__main__":
    analyzer = FinanceAnalyzer('raw_transactions.csv')
    
    print("--- Cleaning Data ---")
    analyzer.clean_data()
    print("Data Cleaned.")
    
    print("\n--- Categorizing Spend ---")
    categorized_df = analyzer.categorize_spend()
    print(categorized_df.head(5))
    
    print("\n--- Monthly Burn Rate ---")
    burn_rate = analyzer.get_monthly_burn()
    print(burn_rate)
