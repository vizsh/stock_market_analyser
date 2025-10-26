"""
Configuration file for stock market analysis model
"""

# Model Configuration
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

# Technical Indicators Configuration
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

# Trading Signal Weights
SIGNAL_WEIGHTS = {
    'technical': 0.40,
    'sentiment': 0.40,
    'prediction': 0.20
}

# Data Configuration
DATA_CONFIG = {
    'default_period': '2y',
    'min_data_points': 100,
    'train_test_split': 0.8
}

# News Sources for Sentiment Analysis
NEWS_SOURCES = [
    'https://finance.yahoo.com',
    'https://www.marketwatch.com',
    'https://www.cnbc.com'
]

# Risk Thresholds
RISK_THRESHOLDS = {
    'high_volatility': 0.03,
    'low_confidence': 0.6,
    'stop_loss_percent': 0.05,
    'take_profit_percent': 0.10
}
