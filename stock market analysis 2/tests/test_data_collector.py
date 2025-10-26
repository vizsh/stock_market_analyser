"""
Unit tests for DataCollector module
"""

import pytest
import pandas as pd
import numpy as np
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from data_collector import DataCollector


class TestDataCollector:
    """Test cases for DataCollector class"""
    
    def test_initialization(self):
        """Test DataCollector initialization"""
        collector = DataCollector('AAPL', '1y')
        assert collector.symbol == 'AAPL'
        assert collector.period == '1y'
        assert collector.data is None
    
    def test_fetch_data(self):
        """Test data fetching"""
        collector = DataCollector('AAPL', '1mo')
        df = collector.fetch_data()
        
        assert df is not None
        assert isinstance(df, pd.DataFrame)
        assert len(df) > 0
        assert 'Close' in df.columns
        assert 'Open' in df.columns
        assert 'High' in df.columns
        assert 'Low' in df.columns
        assert 'Volume' in df.columns
    
    def test_preprocess_data(self):
        """Test data preprocessing"""
        collector = DataCollector('AAPL', '1mo')
        collector.fetch_data()
        df = collector.preprocess_data()
        
        assert df is not None
        assert not df.isnull().any().any()  # No NaN values
        assert len(df) > 0
    
    def test_get_stock_info(self):
        """Test stock info retrieval"""
        collector = DataCollector('AAPL', '1mo')
        collector.fetch_data()
        info = collector.get_stock_info()
        
        assert info is not None
        assert 'symbol' in info
        assert info['symbol'] == 'AAPL'
        assert 'name' in info
    
    def test_invalid_symbol(self):
        """Test handling of invalid symbol"""
        collector = DataCollector('INVALID_SYMBOL_XYZ', '1mo')
        with pytest.raises(Exception):
            collector.fetch_data()
    
    def test_prepare_features(self):
        """Test feature preparation"""
        collector = DataCollector('AAPL', '1mo')
        df = collector.fetch_data()
        df = collector.preprocess_data()
        
        # Add a dummy column to simulate technical indicators
        df['SMA_20'] = df['Close'].rolling(20).mean()
        
        X, y = collector.prepare_features(df)
        
        assert X is not None
        assert y is not None
        assert len(X) == len(y)
        assert len(X) > 0
    
    def test_split_data(self):
        """Test data splitting"""
        collector = DataCollector('AAPL', '1mo')
        df = collector.fetch_data()
        df = collector.preprocess_data()
        df['SMA_20'] = df['Close'].rolling(20).mean()
        
        X, y = collector.prepare_features(df)
        X_train, X_test, y_train, y_test = collector.split_data(X, y, train_size=0.8)
        
        assert len(X_train) > len(X_test)
        assert len(X_train) + len(X_test) == len(X)
        assert len(y_train) == len(X_train)
        assert len(y_test) == len(X_test)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
