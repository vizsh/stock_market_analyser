# API Documentation

## Overview

This document provides detailed API documentation for all modules in the Stock Market Analysis system.

---

## DataCollector

### Class: `DataCollector`

Handles data collection and preprocessing from Yahoo Finance.

#### Constructor

```python
DataCollector(symbol: str, period: str = '2y')
```

**Parameters:**
- `symbol` (str): Stock ticker symbol (e.g., 'AAPL', 'GOOGL')
- `period` (str): Data period. Options: '1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', 'max'

**Example:**
```python
collector = DataCollector('AAPL', '2y')
```

#### Methods

##### `fetch_data()`

Fetches historical stock data from Yahoo Finance.

**Returns:**
- `pd.DataFrame`: DataFrame with OHLCV data

**Raises:**
- `ValueError`: If no data found for symbol

**Example:**
```python
df = collector.fetch_data()
```

##### `preprocess_data()`

Preprocesses data by handling missing values and outliers.

**Returns:**
- `pd.DataFrame`: Preprocessed DataFrame

**Example:**
```python
df = collector.preprocess_data()
```

##### `get_stock_info()`

Retrieves stock information and metadata.

**Returns:**
- `dict`: Dictionary containing:
  - `symbol`: Stock symbol
  - `name`: Company name
  - `sector`: Business sector
  - `industry`: Industry classification
  - `market_cap`: Market capitalization
  - `pe_ratio`: Price-to-earnings ratio
  - `dividend_yield`: Dividend yield
  - `beta`: Stock beta
  - `52w_high`: 52-week high
  - `52w_low`: 52-week low

**Example:**
```python
info = collector.get_stock_info()
print(f"Company: {info['name']}")
```

##### `prepare_features(df: pd.DataFrame)`

Prepares features and target variable for modeling.

**Parameters:**
- `df` (pd.DataFrame): DataFrame with technical indicators

**Returns:**
- `Tuple[pd.DataFrame, pd.Series]`: (features, target)

**Example:**
```python
X, y = collector.prepare_features(df)
```

##### `split_data(X, y, train_size: float = 0.8)`

Splits data into training and testing sets using time series split.

**Parameters:**
- `X` (pd.DataFrame): Features
- `y` (pd.Series): Target variable
- `train_size` (float): Proportion for training (default: 0.8)

**Returns:**
- `Tuple`: (X_train, X_test, y_train, y_test)

**Example:**
```python
X_train, X_test, y_train, y_test = collector.split_data(X, y, 0.8)
```

---

## TechnicalIndicators

### Class: `TechnicalIndicators`

Calculates technical analysis indicators.

#### Static Methods

##### `calculate_all(df: pd.DataFrame)`

Calculates all technical indicators.

**Parameters:**
- `df` (pd.DataFrame): DataFrame with OHLCV data

**Returns:**
- `pd.DataFrame`: DataFrame with added technical indicators

**Indicators Added:**
- Moving Averages (SMA_20, SMA_50, SMA_200)
- Bollinger Bands (BB_Upper, BB_Lower, BB_Middle, BB_Width, BB_Position)
- RSI (Relative Strength Index)
- MACD (MACD, MACD_Signal, MACD_Histogram)
- EMA (EMA_12, EMA_26)
- ATR (Average True Range)
- Stochastic (Stochastic_K, Stochastic_D)
- Volume indicators (Volume_MA_20, Volume_Ratio, OBV, MFI)
- Momentum indicators (ROC, Momentum, Price_Change_Pct, Volatility)

**Example:**
```python
df_with_indicators = TechnicalIndicators.calculate_all(df)
```

##### `add_moving_averages(df: pd.DataFrame)`

Adds Simple Moving Averages.

**Parameters:**
- `df` (pd.DataFrame): Input DataFrame

**Returns:**
- `pd.DataFrame`: DataFrame with SMA_20, SMA_50, SMA_200

##### `add_rsi(df: pd.DataFrame, period: int = 14)`

Adds Relative Strength Index.

**Parameters:**
- `df` (pd.DataFrame): Input DataFrame
- `period` (int): RSI period (default: 14)

**Returns:**
- `pd.DataFrame`: DataFrame with RSI column

##### `get_signal_strength(df: pd.DataFrame)`

Calculates signal strength from technical indicators.

**Parameters:**
- `df` (pd.DataFrame): DataFrame with technical indicators

**Returns:**
- `Dict[str, float]`: Dictionary with signals:
  - `rsi`: RSI signal (-1 to 1)
  - `macd`: MACD signal (-1 to 1)
  - `ma`: Moving average signal (-1 to 1)
  - `bb`: Bollinger Bands signal (-1 to 1)
  - `stochastic`: Stochastic signal (-1 to 1)
  - `overall`: Overall technical signal (-1 to 1)

**Example:**
```python
signals = TechnicalIndicators.get_signal_strength(df)
print(f"Overall signal: {signals['overall']}")
```

---

## PredictiveModels

### Class: `PredictiveModels`

Ensemble of machine learning models for price prediction.

#### Constructor

```python
PredictiveModels(config: dict = None)
```

**Parameters:**
- `config` (dict): Configuration dictionary for models (optional)

**Example:**
```python
from config import MODEL_CONFIG
models = PredictiveModels(config=MODEL_CONFIG)
```

#### Methods

##### `initialize_models()`

Initializes all predictive models.

**Models Initialized:**
- Random Forest Regressor
- Gradient Boosting Regressor
- Support Vector Regression
- LSTM Neural Network

##### `train(X_train, y_train, X_test, y_test)`

Trains all models.

**Parameters:**
- `X_train` (pd.DataFrame): Training features
- `y_train` (pd.Series): Training target
- `X_test` (pd.DataFrame): Test features
- `y_test` (pd.Series): Test target

**Example:**
```python
models.train(X_train, y_train, X_test, y_test)
```

##### `predict(X: pd.DataFrame, days_ahead: int = 1)`

Makes predictions using all models.

**Parameters:**
- `X` (pd.DataFrame): Features for prediction
- `days_ahead` (int): Number of days to predict ahead

**Returns:**
- `Dict[str, np.ndarray]`: Dictionary with predictions from each model

**Example:**
```python
predictions = models.predict(X_latest, days_ahead=5)
```

##### `get_ensemble_prediction(predictions: Dict)`

Gets weighted ensemble prediction.

**Parameters:**
- `predictions` (dict): Dictionary of predictions from each model

**Returns:**
- `float`: Ensemble prediction value

**Example:**
```python
ensemble_pred = models.get_ensemble_prediction(predictions)
```

##### `get_prediction_confidence(predictions: Dict)`

Calculates prediction confidence based on model agreement.

**Parameters:**
- `predictions` (dict): Dictionary of predictions

**Returns:**
- `float`: Confidence score (0-1)

**Example:**
```python
confidence = models.get_prediction_confidence(predictions)
```

##### `get_performance_summary()`

Gets performance metrics summary.

**Returns:**
- `pd.DataFrame`: DataFrame with performance metrics for each model

**Metrics Included:**
- train_mae, test_mae
- train_rmse, test_rmse
- train_r2, test_r2
- train_mape, test_mape

**Example:**
```python
perf_df = models.get_performance_summary()
print(perf_df)
```

---

## SentimentAnalyzer

### Class: `SentimentAnalyzer`

Analyzes news sentiment for stocks.

#### Constructor

```python
SentimentAnalyzer(symbol: str)
```

**Parameters:**
- `symbol` (str): Stock ticker symbol

**Example:**
```python
analyzer = SentimentAnalyzer('AAPL')
```

#### Methods

##### `fetch_news(num_articles: int = 10)`

Fetches news articles for the stock.

**Parameters:**
- `num_articles` (int): Number of articles to fetch

**Returns:**
- `List[Dict]`: List of article dictionaries

**Example:**
```python
articles = analyzer.fetch_news(num_articles=10)
```

##### `analyze_sentiment(text: str)`

Analyzes sentiment of text.

**Parameters:**
- `text` (str): Text to analyze

**Returns:**
- `Dict[str, float]`: Dictionary with:
  - `polarity`: Sentiment polarity (-1 to 1)
  - `subjectivity`: Subjectivity score (0 to 1)
  - `sentiment_score`: Normalized sentiment score

**Example:**
```python
sentiment = analyzer.analyze_sentiment("Stock prices are rising!")
```

##### `get_overall_sentiment()`

Gets overall sentiment from all articles.

**Returns:**
- `Dict[str, float]`: Dictionary with:
  - `average_sentiment`: Average sentiment score
  - `positive_ratio`: Ratio of positive articles
  - `negative_ratio`: Ratio of negative articles
  - `neutral_ratio`: Ratio of neutral articles
  - `sentiment_strength`: Sentiment strength
  - `num_articles`: Number of articles analyzed

**Example:**
```python
overall = analyzer.get_overall_sentiment()
print(f"Average sentiment: {overall['average_sentiment']}")
```

##### `get_sentiment_signal()`

Gets sentiment signal for trading.

**Returns:**
- `float`: Sentiment signal (-1 to 1)

**Example:**
```python
signal = analyzer.get_sentiment_signal()
```

##### `get_sentiment_summary()`

Gets sentiment summary as DataFrame.

**Returns:**
- `pd.DataFrame`: DataFrame with article sentiments

**Example:**
```python
summary_df = analyzer.get_sentiment_summary()
```

---

## TradingSignals

### Class: `TradingSignals`

Generates trading signals from multiple sources.

#### Constructor

```python
TradingSignals(weights: Dict[str, float] = None)
```

**Parameters:**
- `weights` (dict): Dictionary with weights for signal types
  - `technical`: Weight for technical signals (default: 0.40)
  - `sentiment`: Weight for sentiment signals (default: 0.40)
  - `prediction`: Weight for prediction signals (default: 0.20)

**Example:**
```python
signal_gen = TradingSignals(weights={'technical': 0.4, 'sentiment': 0.4, 'prediction': 0.2})
```

#### Methods

##### `generate_signal(...)`

Generates combined trading signal.

**Parameters:**
- `technical_signals` (dict): Technical indicator signals
- `sentiment_signal` (float): Sentiment signal (-1 to 1)
- `prediction_signal` (float): Prediction signal (-1 to 1)
- `current_price` (float): Current stock price
- `predicted_price` (float): Predicted stock price

**Returns:**
- `Dict`: Dictionary with:
  - `signal`: Combined signal value
  - `recommendation`: Trading recommendation (STRONG BUY/BUY/HOLD/SELL/STRONG SELL)
  - `confidence`: Confidence score (0-1)
  - `risk_metrics`: Risk management metrics
  - `explanation`: Human-readable explanation
  - `components`: Signal component breakdown

**Example:**
```python
signal_result = signal_gen.generate_signal(
    tech_signals, sentiment_signal, prediction_signal,
    current_price, predicted_price
)
print(f"Recommendation: {signal_result['recommendation']}")
```

##### `calculate_position_size(...)`

Calculates recommended position size.

**Parameters:**
- `portfolio_value` (float): Total portfolio value
- `risk_per_trade` (float): Risk percentage per trade (e.g., 0.02 for 2%)
- `current_price` (float): Current stock price
- `stop_loss` (float): Stop loss price

**Returns:**
- `Dict`: Dictionary with:
  - `num_shares`: Number of shares to buy
  - `position_value`: Total position value
  - `position_pct`: Position as percentage of portfolio
  - `risk_amount`: Amount at risk

**Example:**
```python
position = signal_gen.calculate_position_size(10000, 0.02, 150, 142.5)
print(f"Buy {position['num_shares']} shares")
```

---

## Visualizer

### Class: `Visualizer`

Creates interactive visualizations using Plotly.

#### Static Methods

##### `create_candlestick_chart(df, predictions=None, show_indicators=None)`

Creates interactive candlestick chart.

**Parameters:**
- `df` (pd.DataFrame): DataFrame with OHLCV and indicators
- `predictions` (dict): Prediction data (optional)
- `show_indicators` (dict): Indicators to show (optional)

**Returns:**
- `go.Figure`: Plotly figure

**Example:**
```python
fig = Visualizer.create_candlestick_chart(df, show_indicators={'sma': True, 'rsi': True})
```

##### `create_prediction_chart(historical_data, predictions, actual_prices=None)`

Creates chart comparing model predictions.

**Parameters:**
- `historical_data` (pd.DataFrame): Historical price data
- `predictions` (dict): Dictionary of predictions
- `actual_prices` (pd.Series): Actual prices (optional)

**Returns:**
- `go.Figure`: Plotly figure

##### `create_performance_chart(performance_metrics)`

Creates chart showing model performance.

**Parameters:**
- `performance_metrics` (pd.DataFrame): Performance metrics

**Returns:**
- `go.Figure`: Plotly figure

##### `create_signal_gauge(signal_value, recommendation)`

Creates gauge chart for trading signal.

**Parameters:**
- `signal_value` (float): Signal value (-1 to 1)
- `recommendation` (str): Trading recommendation

**Returns:**
- `go.Figure`: Plotly figure

##### `create_sentiment_chart(sentiment_df)`

Creates sentiment distribution chart.

**Parameters:**
- `sentiment_df` (pd.DataFrame): Sentiment data

**Returns:**
- `go.Figure`: Plotly figure

---

## Configuration

### config.py

Configuration file with all system settings.

#### MODEL_CONFIG

Dictionary with model hyperparameters:

```python
MODEL_CONFIG = {
    'random_forest': {
        'n_estimators': 100,
        'max_depth': 10,
        'random_state': 42
    },
    'gradient_boosting': {
        'n_estimators': 100,
        'learning_rate': 0.1,
        'max_depth': 5,
        'random_state': 42
    },
    'svr': {
        'kernel': 'rbf',
        'C': 100,
        'gamma': 0.1,
        'epsilon': 0.1
    },
    'lstm': {
        'units': 50,
        'dropout': 0.2,
        'epochs': 50,
        'batch_size': 32,
        'lookback': 60
    }
}
```

#### TECHNICAL_INDICATORS

Technical indicator settings:

```python
TECHNICAL_INDICATORS = {
    'ma_periods': [20, 50, 200],
    'ema_periods': [12, 26],
    'rsi_period': 14,
    'macd_fast': 12,
    'macd_slow': 26,
    'macd_signal': 9,
    'bollinger_period': 20,
    'bollinger_std': 2,
    'atr_period': 14,
    'stochastic_period': 14
}
```

#### SIGNAL_WEIGHTS

Trading signal weights:

```python
SIGNAL_WEIGHTS = {
    'technical': 0.40,
    'sentiment': 0.40,
    'prediction': 0.20
}
```

---

## Error Handling

All modules implement robust error handling:

- **Data Collection**: Handles invalid symbols, network errors
- **Model Training**: Handles insufficient data, convergence issues
- **Sentiment Analysis**: Handles API failures, parsing errors
- **Visualization**: Handles missing data, invalid parameters

**Example:**
```python
try:
    collector = DataCollector('AAPL', '2y')
    df = collector.fetch_data()
except ValueError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

---

## Best Practices

1. **Always preprocess data** before adding technical indicators
2. **Train models** with sufficient historical data (minimum 1 year)
3. **Validate predictions** using confidence scores
4. **Use ensemble predictions** for better accuracy
5. **Consider multiple signals** (technical, sentiment, prediction)
6. **Set appropriate stop-loss** levels for risk management
7. **Test thoroughly** before live trading

---

## Examples

### Complete Workflow Example

```python
from data_collector import DataCollector
from technical_indicators import TechnicalIndicators
from predictive_models import PredictiveModels
from sentiment_analysis import SentimentAnalyzer
from trading_signals import TradingSignals
from config import MODEL_CONFIG, SIGNAL_WEIGHTS

# 1. Collect and prepare data
collector = DataCollector('AAPL', '2y')
df = collector.fetch_data()
df = collector.preprocess_data()
df = TechnicalIndicators.calculate_all(df)

# 2. Train models
X, y = collector.prepare_features(df)
X_train, X_test, y_train, y_test = collector.split_data(X, y)

models = PredictiveModels(config=MODEL_CONFIG)
models.train(X_train, y_train, X_test, y_test)

# 3. Make predictions
predictions = models.predict(X_test.tail(100))
ensemble_pred = models.get_ensemble_prediction(predictions)
confidence = models.get_prediction_confidence(predictions)

# 4. Analyze sentiment
sentiment = SentimentAnalyzer('AAPL')
sentiment_signal = sentiment.get_sentiment_signal()

# 5. Generate trading signal
tech_signals = TechnicalIndicators.get_signal_strength(df)
current_price = df['Close'].iloc[-1]
prediction_signal = (ensemble_pred - current_price) / current_price

signal_gen = TradingSignals(weights=SIGNAL_WEIGHTS)
signal_result = signal_gen.generate_signal(
    tech_signals, sentiment_signal, prediction_signal,
    current_price, ensemble_pred
)

print(f"Recommendation: {signal_result['recommendation']}")
print(f"Confidence: {signal_result['confidence']:.2%}")
```

---

For more information, see the main [README.md](README.md) file.
