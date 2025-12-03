# 🛡️ SENTINEL - Predictive Intelligence Platform

Predict customer churn and employee burnout before it happens.

## Features

- **📤 Data Upload**: CSV/Excel support for customer and employee data
- **🔮 AI Predictions**: XGBoost-powered risk predictions
- **📊 Analytics**: Deep dive into data patterns
- **⚡ Actions**: Automated retention recommendations
- **📈 Dashboard**: Real-time risk monitoring

## Quick Start

### 1. Activate virtual environment
```bash
venv\Scripts\activate
```

### 2. Run the app
```bash
streamlit run app.py
```
Or just double-click `run.bat`

### 3. Open in browser
Go to: http://localhost:8501

## Project Structure
```
sentinel/
├── app.py                    # Main Streamlit application
├── run.bat                   # Easy launcher script
├── requirements.txt          # Python dependencies
├── app/
│   ├── models/
│   │   └── predictor.py      # ML prediction models
│   └── utils/
│       └── data_generator.py # Sample data generator
├── data/                     # Sample datasets
└── uploads/                  # User uploaded files
```

## How It Works

1. **Upload Data**: Upload your customer or employee CSV
2. **AI Analysis**: XGBoost model analyzes patterns
3. **Risk Scores**: Each person gets a 0-100% risk score
4. **Explanations**: See WHY someone is at risk
5. **Actions**: Get specific recommendations to retain them

## Tech Stack

- **Frontend**: Streamlit
- **ML**: XGBoost, Scikit-learn
- **Data**: Pandas, NumPy
- **Charts**: Plotly

---
Built with ❤️ using Python