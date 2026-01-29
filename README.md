# Personal Finance Intelligence Tool

A comprehensive tool to generate, analyze, and visualize personal finance data. Built in three strictly independent layers as a portfolio project.

## Project Structure

The project is divided into three modules:

1.  **Stage 1: The Engineering Layer (`data_gen.py`)**
    *   Generates realistic synthetic transaction data using `faker`.
    *   Injects "chaos" elements (frequent merchants, realistic dates) to simulate real-world spending habits.
    *   Outputs: `raw_transactions.csv`.

2.  **Stage 2: The Analytical Brain (`finance_engine.py`)**
    *   Processes raw data using `pandas`.
    *   Cleans dates and categorization logic.
    *   Computes monthly burn rates and category aggregates.

3.  **Stage 3: The Storytelling Layer (`dashboard.py` & `main.py`)**
    *   Orchestrates the pipeline.
    *   Generates interactive charts using `plotly`.
    *   Outputs: `finance_report.html`.

## Setup & Installation

1.  **Clone or Download** the project repository.
2.  **Set up a Virtual Environment** (optional but recommended):
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```
3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the full pipeline (Data Gen -> Analysis -> Dashboard):

```bash
python main.py
```

This will:
1.  Check for `raw_transactions.csv` (or generate it if missing).
2.  Clean and categorize the transactions.
3.  Generate `finance_report.html`.
4.  Open `finance_report.html` in your web browser to view the interactive dashboard.

## Files
- `main.py`: Entry point for the application.
- `data_gen.py`: Data generation module.
- `finance_engine.py`: Data analysis class.
- `dashboard.py`: Visualization logic.
- `requirements.txt`: Project dependencies.
