"""
Unit tests for TechnicalIndicators module
"""

import pytest
import pandas as pd
import numpy as np
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from technical_indicators import TechnicalIndicators
from data_collector import DataCollector


class TestTechnicalIndicators:
    """Test cases for TechnicalIndicators class"""
    
    @pytest.fixture
    def sample_data(self):
        """Create sample stock data for testing"""
        collector = DataCollector('AAPL', '6mo')
        df = collector.fetch_data()
        return collector.preprocess_data()
    
    def test_calculate_all(self, sample_data):
        """Test calculation of all indicators"""
        df = TechnicalIndicators.calculate_all(sample_data)
        
        assert 'SMA_20' in df.columns
        assert 'SMA_50' in df.columns
        assert 'RSI' in df.columns
        assert 'MACD' in df.columns
        assert 'BB_Upper' in df.columns
        assert 'BB_Lower' in df.columns
        assert not df.isnull().any().any()
    
    def test_moving_averages(self, sample_data):
        """Test moving averages calculation"""
        df = TechnicalIndicators.add_moving_averages(sample_data)
        
        assert 'SMA_20' in df.columns
        assert 'SMA_50' in df.columns
        assert 'SMA_200' in df.columns
    
    def test_rsi(self, sample_data):
        """Test RSI calculation"""
        df = TechnicalIndicators.add_rsi(sample_data)
        
        assert 'RSI' in df.columns
        # RSI should be between 0 and 100
        assert df['RSI'].dropna().min() >= 0
        assert df['RSI'].dropna().max() <= 100
    
    def test_macd(self, sample_data):
        """Test MACD calculation"""
        df = TechnicalIndicators.add_macd(sample_data)
        
        assert 'MACD' in df.columns
        assert 'MACD_Signal' in df.columns
        assert 'MACD_Histogram' in df.columns
    
    def test_bollinger_bands(self, sample_data):
        """Test Bollinger Bands calculation"""
        df = TechnicalIndicators.add_bollinger_bands(sample_data)
        
        assert 'BB_Upper' in df.columns
        assert 'BB_Lower' in df.columns
        assert 'BB_Middle' in df.columns
        # Upper band should be above lower band
        assert (df['BB_Upper'].dropna() >= df['BB_Lower'].dropna()).all()
    
    def test_signal_strength(self, sample_data):
        """Test signal strength calculation"""
        df = TechnicalIndicators.calculate_all(sample_data)
        signals = TechnicalIndicators.get_signal_strength(df)
        
        assert 'rsi' in signals
        assert 'macd' in signals
        assert 'ma' in signals
        assert 'overall' in signals
        
        # Signals should be between -1 and 1
        for key, value in signals.items():
            assert -1 <= value <= 1


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
