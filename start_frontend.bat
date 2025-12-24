@echo off
echo Starting MoneyMate Frontend...
echo.
cd /d "%~dp0"
streamlit run frontend/Home.py --server.port 8501
