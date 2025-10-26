"""
Integration tests for the complete workflow
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from data_collector import DataCollector
from technical_indicators import TechnicalIndicators
from predictive_models import PredictiveModels
from sentiment_analysis import SentimentAnalyzer
from trading_signals import TradingSignals
from config import MODEL_CONFIG, SIGNAL_WEIGHTS


class TestIntegration:
    """Integration tests for complete workflow"""
    
    @pytest.fixture
    def prepared_data(self):
        """Prepare data for testing"""
        collector = DataCollector('AAPL', '1y')
        df = collector.fetch_data()
        df = collector.preprocess_data()
        df = TechnicalIndicators.calculate_all(df)
        return df, collector
    
    def test_complete_workflow(self, prepared_data):
        """Test complete analysis workflow"""
        df, collector = prepared_data
        
        # 1. Data collection - already done
        assert df is not None
        assert len(df) > 100
        
        # 2. Technical indicators - already calculated
        assert 'RSI' in df.columns
        assert 'MACD' in df.columns
        
        # 3. Prepare for modeling
        X, y = collector.prepare_features(df)
        X_train, X_test, y_train, y_test = collector.split_data(X, y, train_size=0.8)
        
        assert len(X_train) > 0
        assert len(X_test) > 0
        
        # 4. Train models (with reduced data for faster testing)
        config = MODEL_CONFIG.copy()
        config['lstm']['epochs'] = 5  # Reduce epochs for testing
        
        models = PredictiveModels(config=config)
        models.train(X_train, y_train, X_test, y_test)
        
        assert models.is_trained
        assert len(models.performance_metrics) > 0
        
        # 5. Make predictions
        predictions = models.predict(X_test.tail(100))
        
        assert len(predictions) > 0
        assert 'random_forest' in predictions
        
        # 6. Get ensemble prediction
        ensemble_pred = models.get_ensemble_prediction(predictions)
        assert ensemble_pred > 0
        
        # 7. Sentiment analysis
        sentiment = SentimentAnalyzer('AAPL')
        sentiment_signal = sentiment.get_sentiment_signal()
        assert -1 <= sentiment_signal <= 1
        
        # 8. Trading signals
        tech_signals = TechnicalIndicators.get_signal_strength(df)
        current_price = df['Close'].iloc[-1]
        
        prediction_signal = (ensemble_pred - current_price) / current_price
        prediction_signal = max(-1, min(1, prediction_signal * 10))
        
        signal_gen = TradingSignals(weights=SIGNAL_WEIGHTS)
        signal_result = signal_gen.generate_signal(
            tech_signals, sentiment_signal, prediction_signal,
            current_price, ensemble_pred
        )
        
        assert 'recommendation' in signal_result
        assert signal_result['recommendation'] in ['STRONG BUY', 'BUY', 'HOLD', 'SELL', 'STRONG SELL']
        assert 0 <= signal_result['confidence'] <= 1
    
    def test_error_handling(self):
        """Test error handling in workflow"""
        # Test invalid symbol
        with pytest.raises(Exception):
            collector = DataCollector('INVALID_XYZ', '1mo')
            collector.fetch_data()
    
    def test_model_performance_metrics(self, prepared_data):
        """Test that models produce valid performance metrics"""
        df, collector = prepared_data
        
        X, y = collector.prepare_features(df)
        X_train, X_test, y_train, y_test = collector.split_data(X, y, train_size=0.8)
        
        config = MODEL_CONFIG.copy()
        config['lstm']['epochs'] = 5
        
        models = PredictiveModels(config=config)
        models.train(X_train, y_train, X_test, y_test)
        
        perf_summary = models.get_performance_summary()
        
        assert not perf_summary.empty
        assert 'test_mae' in perf_summary.columns
        assert 'test_r2' in perf_summary.columns
        
        # Check that metrics are reasonable
        for model in perf_summary.index:
            assert perf_summary.loc[model, 'test_mae'] >= 0
            assert -1 <= perf_summary.loc[model, 'test_r2'] <= 1


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
