import os
import data_gen
from finance_engine import FinanceAnalyzer
import dashboard

if __name__ == "__main__":
    print("--- Personal Finance Intelligence Tool ---")
    
    # Stage 1: Data Check / Generation
    if not os.path.exists('raw_transactions.csv'):
        print("Generating Data...")
        count = data_gen.generate_data()
        print(f"Generated {count} transactions.")
    else:
        print("Data found (raw_transactions.csv).")

    # Stage 2: Analysis
    print("Initializing Analytics Engine...")
    analyzer = FinanceAnalyzer('raw_transactions.csv')
    analyzer.clean_data()
    analyzer.categorize_spend()
    print("Data Processed.")

    # Stage 3: Visualization
    print("Generating Dashboard...")
    dashboard.generate_dashboard(analyzer)
    
    print("\nSUCCESS: Report saved to 'finance_report.html'. Open this file in your browser to view.")
