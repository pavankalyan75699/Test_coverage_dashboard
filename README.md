Test Coverage Dashboard
========================

Overview:
This project provides a visual dashboard for analyzing Python test coverage using coverage.py, pytest, matplotlib, and Streamlit.

Features:
- Overall test coverage metrics
- File-level coverage details
- Missing lines detection
- Color-coded bar chart
- Sorting and filtering options
- CSV and Excel export

Project Structure:
- app/ : Contains main application logic
- tests/ : Contains unit tests
- parser.py : Parses coverage.xml
- plotter.py : Generates plots
- dashboard.py : Streamlit dashboard UI

How to Run:
1. Install dependencies:
   pip install pytest coverage streamlit matplotlib pandas openpyxl
2. Run tests:
   coverage run -m pytest
   coverage xml
3. Start dashboard:
   streamlit run dashboard.py
