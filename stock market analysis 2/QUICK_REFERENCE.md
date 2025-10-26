# Quick Reference Guide

## Installation & Setup

```bash
# Run setup script (Windows)
setup.bat

# Or manual installation
pip install -r requirements.txt
```

## Running the Application

```bash
# Quick start (Windows)
run.bat

# Or manual start
streamlit run app.py
```

## Command Line Usage

```bash
# Run example analysis
python example_usage.py

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=. --cov-report=html
```

## Basic Python Usage

```python
from data_collector import DataCollector
from technical_indicators import TechnicalIndicators
from predictive_models import PredictiveModels

# Collect data
collector = DataCollector('AAPL', '2y')
df = collector.fetch_data()
df = TechnicalIndicators.calculate_all(df)

# Train and predict
X, y = collector.prepare_features(df)
X_train, X_test, y_train, y_test = collector.split_data(X, y)

models = PredictiveModels()
models.train(X_train, y_train, X_test, y_test)
predictions = models.predict(X_test.tail(100))
```

## Key Modules

| Module | Purpose |
|--------|---------|
| `data_collector.py` | Data fetching & preprocessing |
| `technical_indicators.py` | Technical analysis |
| `predictive_models.py` | ML predictions |
| `sentiment_analysis.py` | News sentiment |
| `trading_signals.py` | Trading signals |
| `visualization.py` | Charts & graphs |

## Trading Signals

| Signal | Recommendation |
|--------|----------------|
| > 0.3 | STRONG BUY |
| 0.1 to 0.3 | BUY |
| -0.1 to 0.1 | HOLD |
| -0.3 to -0.1 | SELL |
| < -0.3 | STRONG SELL |

## Popular Stock Symbols

- AAPL (Apple)
- GOOGL (Google)
- MSFT (Microsoft)
- TSLA (Tesla)
- AMZN (Amazon)
- META (Meta/Facebook)
- NVDA (NVIDIA)

## Documentation Files

- **README.md** - Project overview
- **USAGE_GUIDE.md** - Detailed usage instructions
- **API_DOCUMENTATION.md** - Complete API reference
- **CHANGELOG.md** - Version history
