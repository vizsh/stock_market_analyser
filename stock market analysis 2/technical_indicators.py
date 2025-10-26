"""
Technical Analysis Indicators Module
Calculates various technical indicators for stock analysis
"""

import pandas as pd
import numpy as np
from typing import Dict
import logging

logger = logging.getLogger(__name__)


class TechnicalIndicators:
    """Calculate technical indicators for stock data"""
    
    @staticmethod
    def calculate_all(df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate all technical indicators
        
        Args:
            df: DataFrame with OHLCV data
            
        Returns:
            DataFrame with added technical indicators
        """
        df = df.copy()
        
        try:
            # Moving Averages
            df = TechnicalIndicators.add_moving_averages(df)
            
            # Bollinger Bands
            df = TechnicalIndicators.add_bollinger_bands(df)
            
            # RSI
            df = TechnicalIndicators.add_rsi(df)
            
            # MACD
            df = TechnicalIndicators.add_macd(df)
            
            # EMA
            df = TechnicalIndicators.add_ema(df)
            
            # ATR (Average True Range)
            df = TechnicalIndicators.add_atr(df)
            
            # Stochastic Oscillator
            df = TechnicalIndicators.add_stochastic(df)
            
            # Volume indicators
            df = TechnicalIndicators.add_volume_indicators(df)
            
            # Price momentum
            df = TechnicalIndicators.add_momentum_indicators(df)
            
            # Remove NaN values - comprehensive cleaning
            # First, forward fill then backward fill
            df = df.ffill().bfill()
            
            # Replace any infinite values with NaN, then fill
            df = df.replace([np.inf, -np.inf], np.nan)
            df = df.ffill().bfill()
            
            # Final safety: fill any remaining NaN with 0
            df = df.fillna(0)
            
            logger.info(f"Calculated {len(df.columns)} features including technical indicators")
            
        except Exception as e:
            logger.error(f"Error calculating technical indicators: {str(e)}")
            raise
        
        return df
    
    @staticmethod
    def add_moving_averages(df: pd.DataFrame) -> pd.DataFrame:
        """Add Simple Moving Averages"""
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        df['SMA_200'] = df['Close'].rolling(window=200).mean()
        return df
    
    @staticmethod
    def add_bollinger_bands(df: pd.DataFrame, period: int = 20, std: int = 2) -> pd.DataFrame:
        """Add Bollinger Bands"""
        df['BB_Middle'] = df['Close'].rolling(window=period).mean()
        bb_std = df['Close'].rolling(window=period).std()
        df['BB_Upper'] = df['BB_Middle'] + (bb_std * std)
        df['BB_Lower'] = df['BB_Middle'] - (bb_std * std)
        df['BB_Width'] = df['BB_Upper'] - df['BB_Lower']
        df['BB_Position'] = (df['Close'] - df['BB_Lower']) / (df['BB_Upper'] - df['BB_Lower'])
        return df
    
    @staticmethod
    def add_rsi(df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """Add Relative Strength Index"""
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        return df
    
    @staticmethod
    def add_macd(df: pd.DataFrame, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
        """Add MACD (Moving Average Convergence Divergence)"""
        exp1 = df['Close'].ewm(span=fast, adjust=False).mean()
        exp2 = df['Close'].ewm(span=slow, adjust=False).mean()
        df['MACD'] = exp1 - exp2
        df['MACD_Signal'] = df['MACD'].ewm(span=signal, adjust=False).mean()
        df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
        return df
    
    @staticmethod
    def add_ema(df: pd.DataFrame) -> pd.DataFrame:
        """Add Exponential Moving Averages"""
        df['EMA_12'] = df['Close'].ewm(span=12, adjust=False).mean()
        df['EMA_26'] = df['Close'].ewm(span=26, adjust=False).mean()
        return df
    
    @staticmethod
    def add_atr(df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """Add Average True Range"""
        high_low = df['High'] - df['Low']
        high_close = np.abs(df['High'] - df['Close'].shift())
        low_close = np.abs(df['Low'] - df['Close'].shift())
        
        ranges = pd.concat([high_low, high_close, low_close], axis=1)
        true_range = ranges.max(axis=1)  # Use pandas max instead of numpy
        df['ATR'] = true_range.rolling(period).mean()
        return df
    
    @staticmethod
    def add_stochastic(df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """Add Stochastic Oscillator"""
        low_min = df['Low'].rolling(window=period).min()
        high_max = df['High'].rolling(window=period).max()
        
        df['Stochastic_K'] = 100 * (df['Close'] - low_min) / (high_max - low_min)
        df['Stochastic_D'] = df['Stochastic_K'].rolling(window=3).mean()
        return df
    
    @staticmethod
    def add_volume_indicators(df: pd.DataFrame) -> pd.DataFrame:
        """Add volume-based indicators"""
        # Volume Moving Average
        df['Volume_MA_20'] = df['Volume'].rolling(window=20).mean()
        
        # Volume Ratio
        df['Volume_Ratio'] = df['Volume'] / df['Volume_MA_20']
        
        # On-Balance Volume (OBV)
        df['OBV'] = (np.sign(df['Close'].diff()) * df['Volume']).fillna(0).cumsum()
        
        # Money Flow Index (MFI)
        typical_price = (df['High'] + df['Low'] + df['Close']) / 3
        money_flow = typical_price * df['Volume']
        
        positive_flow = money_flow.where(typical_price > typical_price.shift(1), 0).rolling(14).sum()
        negative_flow = money_flow.where(typical_price < typical_price.shift(1), 0).rolling(14).sum()
        
        mfi_ratio = positive_flow / negative_flow
        df['MFI'] = 100 - (100 / (1 + mfi_ratio))
        
        return df
    
    @staticmethod
    def add_momentum_indicators(df: pd.DataFrame) -> pd.DataFrame:
        """Add momentum indicators"""
        # Rate of Change
        df['ROC'] = ((df['Close'] - df['Close'].shift(10)) / df['Close'].shift(10)) * 100
        
        # Momentum
        df['Momentum'] = df['Close'] - df['Close'].shift(10)
        
        # Price change percentage
        df['Price_Change_Pct'] = df['Close'].pct_change() * 100
        
        # Volatility (standard deviation of returns)
        df['Volatility'] = df['Price_Change_Pct'].rolling(window=20).std()
        
        return df
    
    @staticmethod
    def get_signal_strength(df: pd.DataFrame) -> Dict[str, float]:
        """
        Calculate signal strength from technical indicators
        
        Args:
            df: DataFrame with technical indicators
            
        Returns:
            Dictionary with signal strengths
        """
        latest = df.iloc[-1]
        signals = {}
        
        # RSI Signal
        if latest['RSI'] < 30:
            signals['rsi'] = 1.0  # Oversold - Buy
        elif latest['RSI'] > 70:
            signals['rsi'] = -1.0  # Overbought - Sell
        else:
            signals['rsi'] = 0.0  # Neutral
        
        # MACD Signal
        if latest['MACD'] > latest['MACD_Signal']:
            signals['macd'] = 1.0  # Bullish
        else:
            signals['macd'] = -1.0  # Bearish
        
        # Moving Average Signal
        if latest['Close'] > latest['SMA_50'] > latest['SMA_200']:
            signals['ma'] = 1.0  # Bullish
        elif latest['Close'] < latest['SMA_50'] < latest['SMA_200']:
            signals['ma'] = -1.0  # Bearish
        else:
            signals['ma'] = 0.0  # Neutral
        
        # Bollinger Bands Signal
        if latest['Close'] < latest['BB_Lower']:
            signals['bb'] = 1.0  # Oversold
        elif latest['Close'] > latest['BB_Upper']:
            signals['bb'] = -1.0  # Overbought
        else:
            signals['bb'] = 0.0  # Neutral
        
        # Stochastic Signal
        if latest['Stochastic_K'] < 20:
            signals['stochastic'] = 1.0  # Oversold
        elif latest['Stochastic_K'] > 80:
            signals['stochastic'] = -1.0  # Overbought
        else:
            signals['stochastic'] = 0.0  # Neutral
        
        # Overall technical signal (average)
        signals['overall'] = np.mean(list(signals.values()))
        
        return signals
