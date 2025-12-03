@echo off
echo.
echo  ========================================
echo     SENTINEL - Predictive Intelligence
echo  ========================================
echo.
echo  Starting application...
echo.
call venv\Scripts\activate
streamlit run app.py
pause