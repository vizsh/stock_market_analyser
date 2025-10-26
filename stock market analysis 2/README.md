# 📈 Stock Market Analysis Model

A comprehensive stock market analysis system that combines multiple predictive approaches with technical analysis, sentiment analysis, and interactive visualizations.

## 🌟 Features

### Predictive Models
- **Multi-Model Ensemble Approach**
  - Random Forest Regressor
  - Gradient Boosting Regressor
  - Support Vector Regression (SVR)
  - LSTM Neural Network
  - Automatic model training and ensemble predictions
  - Model performance metrics (MAE, MAPE, R² Score)

### Technical Analysis
- **Price Indicators**
  - Moving Averages (SMA 20, 50, 200)
  - Exponential Moving Averages (EMA 12, 26)
  - Bollinger Bands (Upper/Lower/Width)
  - RSI (Relative Strength Index)
  - MACD (Moving Average Convergence Divergence)
  - ATR (Average True Range)
  - Stochastic Oscillator
  
- **Volume Analysis**
  - Volume Moving Average
  - Volume Ratio
  - On-Balance Volume (OBV)
  - Money Flow Index (MFI)

- **Momentum Indicators**
  - Rate of Change (ROC)
  - Momentum
  - Price Change Percentage
  - Volatility

### Sentiment Analysis
- Real-time news fetching from multiple sources
- Sentiment scoring for individual articles
- Overall market sentiment calculation
- Sentiment distribution visualization
- Integration with trading signals

### Trading Signals
- **Combined Signal Generation**
  - Technical indicators (40% weight)
  - Sentiment analysis (40% weight)
  - Model predictions (20% weight)
  - Clear BUY/HOLD/SELL recommendations
  - Detailed signal explanations

- **Risk Management**
  - Prediction confidence metrics
  - Stop-loss calculations
  - Take-profit targets
  - Risk/reward ratios
  - Position sizing recommendations

### Visualization
- **Interactive Plotly Charts**
  - Candlestick patterns
  - Technical indicators overlay
  - Prediction visualization
  - Volume profile
  - RSI and MACD subplots
  - Performance comparison charts
  - Sentiment distribution

### User Interface
- Modern Streamlit web application
- Stock symbol selection
- Prediction timeframe selection (1-30 days)
- Technical indicator toggles
- Interactive charts
- Real-time analysis
- Performance metrics display

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone or download the repository**
```bash
cd "stock market analysis 2"
```

2. **Create a virtual environment (recommended)**
```bash
python -m venv venv
```

3. **Activate the virtual environment**
- Windows:
```bash
venv\Scripts\activate
```
- Linux/Mac:
```bash
source venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 📖 Usage

### Running the Application

1. **Start the Streamlit app**
```bash
streamlit run app.py
```

2. **Open your browser**
The app will automatically open at `http://localhost:8501`

### Using the Dashboard

1. **Enter Stock Symbol**
   - Enter a valid stock ticker (e.g., AAPL, GOOGL, MSFT)
   - Select the data period (1y, 2y, 5y, max)
   - Click "Load Data"

2. **Train Models**
   - After data is loaded, click "Train Models"
   - Wait for training to complete (may take a few minutes)

3. **Explore Analysis**
   - **Price Chart**: View interactive candlestick chart with technical indicators
   - **Predictions**: See model predictions and performance metrics
   - **Sentiment**: Analyze news sentiment for the stock
   - **Trading Signals**: Get buy/sell/hold recommendations
   - **Performance**: View historical performance analysis

### Configuration

Edit `config.py` to customize:
- Model parameters
- Technical indicator settings
- Signal weights
- Risk thresholds

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_data_collector.py -v

# Run with coverage
pytest tests/ --cov=. --cov-report=html
```

## 📁 Project Structure

```
stock market analysis 2/
├── app.py                      # Main Streamlit application
├── config.py                   # Configuration settings
├── data_collector.py           # Data collection and preprocessing
├── technical_indicators.py     # Technical analysis indicators
├── predictive_models.py        # ML models (RF, GB, SVR, LSTM)
├── sentiment_analysis.py       # News sentiment analysis
├── trading_signals.py          # Trading signal generation
├── visualization.py            # Plotly visualizations
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── tests/                      # Test suite
    ├── __init__.py
    ├── test_data_collector.py
    ├── test_technical_indicators.py
    └── test_integration.py
```

## 🔧 Module Documentation

### DataCollector
Handles data fetching and preprocessing from Yahoo Finance.

**Key Methods:**
- `fetch_data()`: Fetch historical stock data
- `preprocess_data()`: Clean and prepare data
- `prepare_features()`: Create feature matrix for modeling
- `split_data()`: Split into train/test sets

### TechnicalIndicators
Calculates technical analysis indicators.

**Key Methods:**
- `calculate_all()`: Calculate all indicators
- `add_moving_averages()`: Add SMA indicators
- `add_rsi()`: Add RSI indicator
- `add_macd()`: Add MACD indicator
- `get_signal_strength()`: Get trading signals from indicators

### PredictiveModels
Ensemble of machine learning models for price prediction.

**Key Methods:**
- `initialize_models()`: Initialize all models
- `train()`: Train all models
- `predict()`: Make predictions
- `get_ensemble_prediction()`: Get weighted ensemble prediction
- `get_prediction_confidence()`: Calculate prediction confidence

### SentimentAnalyzer
Analyzes news sentiment for stocks.

**Key Methods:**
- `fetch_news()`: Fetch recent news articles
- `analyze_sentiment()`: Analyze text sentiment
- `get_overall_sentiment()`: Get aggregated sentiment metrics
- `get_sentiment_signal()`: Get sentiment trading signal

### TradingSignals
Generates trading signals from multiple sources.

**Key Methods:**
- `generate_signal()`: Generate combined trading signal
- `calculate_position_size()`: Calculate recommended position size
- `_calculate_risk_metrics()`: Calculate risk metrics

### Visualizer
Creates interactive visualizations.

**Key Methods:**
- `create_candlestick_chart()`: Create price chart with indicators
- `create_prediction_chart()`: Create prediction comparison chart
- `create_performance_chart()`: Create model performance chart
- `create_signal_gauge()`: Create trading signal gauge
- `create_sentiment_chart()`: Create sentiment distribution chart

## 📊 Model Performance

The system uses an ensemble of four models:

1. **Random Forest**: Robust to overfitting, handles non-linear relationships
2. **Gradient Boosting**: Sequential learning, high accuracy
3. **SVR**: Effective for high-dimensional data
4. **LSTM**: Captures temporal dependencies in time series

Performance metrics tracked:
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score
- Mean Absolute Percentage Error (MAPE)

## ⚠️ Disclaimer

**This tool is for educational and research purposes only.**

- Not financial advice
- Past performance does not guarantee future results
- Always conduct your own research
- Consult with financial advisors before making investment decisions
- Use at your own risk

## 🛠️ Troubleshooting

### Common Issues

**1. Data fetching fails**
- Check internet connection
- Verify stock symbol is valid
- Try a different time period

**2. Model training is slow**
- Reduce data period
- Decrease LSTM epochs in config.py
- Use a machine with more RAM/CPU

**3. Import errors**
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version (3.8+)

**4. Streamlit port already in use**
```bash
streamlit run app.py --server.port 8502
```

## 🔮 Future Enhancements

Potential improvements:
- Additional technical indicators (Ichimoku, Fibonacci)
- Pattern recognition (Head & Shoulders, Double Top/Bottom)
- Options data integration
- Market breadth indicators
- Portfolio optimization
- Real-time data streaming
- Backtesting framework
- Multi-stock comparison
- Sector analysis
- API endpoints for programmatic access

## 📝 License

This project is provided as-is for educational purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📧 Support

For questions or issues, please open an issue in the repository.

---

**Happy Trading! 📈💰**

Remember: The stock market involves risk. This tool helps with analysis but should not be your only source for investment decisions.
