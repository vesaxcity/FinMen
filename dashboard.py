import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from finance_engine import FinanceAnalyzer

def generate_dashboard(analyzer_instance):
    """
    Generates a dashboard with:
    1. Donut chart: Spending by Category
    2. Bar chart: Monthly Burn Rate
    Saves to 'finance_report.html'
    """
    df = analyzer_instance.df
    
    # --- Chart 1: Donut Chart (Spending by Category) ---
    category_spend = df.groupby('Category')['Amount'].sum().reset_index()
    fig1 = px.pie(category_spend, values='Amount', names='Category', hole=0.4, 
                  title='Total Spending by Category')
    
    # --- Chart 2: Bar Chart (Monthly Burn Rate) ---
    monthly_burn = analyzer_instance.get_monthly_burn()
    fig2 = px.bar(monthly_burn, x='Month', y='Amount', 
                  title='Monthly Burn Rate', 
                  labels={'Amount': 'Total Spent ($)', 'Month': 'Month'},
                  color='Amount')
    
    # Combine into one HTML file using simple HTML string manipulation or subplot
    # Ideally, we want a nice layout, so let's stick to writing them sequentially 
    # or using plotly's write_html with include_plotlyjs='cdn'
    
    with open('finance_report.html', 'w') as f:
        f.write("<html><head><title>Personal Finance Report</title></head><body>")
        f.write("<h1 style='text-align:center; font-family:Arial'>Personal Finance Intelligence Report</h1>")
        f.write(fig1.to_html(full_html=False, include_plotlyjs='cdn'))
        f.write("<hr>")
        f.write(fig2.to_html(full_html=False, include_plotlyjs='cdn'))
        f.write("</body></html>")
        
    print("Dashboard generated: finance_report.html")

if __name__ == "__main__":
    analyzer = FinanceAnalyzer('raw_transactions.csv')
    analyzer.clean_data()
    analyzer.categorize_spend()
    generate_dashboard(analyzer)
