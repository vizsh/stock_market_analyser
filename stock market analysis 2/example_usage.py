"""
Example Usage Script
Demonstrates how to use the stock analysis system programmatically
"""

from data_collector import DataCollector
from technical_indicators import TechnicalIndicators
from predictive_models import PredictiveModels
from sentiment_analysis import SentimentAnalyzer
from trading_signals import TradingSignals
from config import MODEL_CONFIG, SIGNAL_WEIGHTS
import pandas as pd


def analyze_stock(symbol: str, period: str = '2y'):
    """
    Complete stock analysis workflow
    
    Args:
        symbol: Stock ticker symbol
        period: Data period
    """
    print(f"\n{'='*60}")
    print(f"Analyzing {symbol}")
    print(f"{'='*60}\n")
    
    # Step 1: Collect Data
    print("📊 Step 1: Collecting data...")
    collector = DataCollector(symbol, period)
    df = collector.fetch_data()
    df = collector.preprocess_data()
    print(f"✅ Loaded {len(df)} data points")
    
    # Get stock info
    info = collector.get_stock_info()
    print(f"\nCompany: {info['name']}")
    print(f"Sector: {info['sector']}")
    print(f"Market Cap: ${info['market_cap']/1e9:.2f}B")
    
    # Step 2: Calculate Technical Indicators
    print("\n📈 Step 2: Calculating technical indicators...")
    df = TechnicalIndicators.calculate_all(df)
    print(f"✅ Calculated {len(df.columns)} features")
    
    # Get technical signals
    tech_signals = TechnicalIndicators.get_signal_strength(df)
    print(f"\nTechnical Signals:")
    print(f"  RSI Signal: {tech_signals['rsi']:.2f}")
    print(f"  MACD Signal: {tech_signals['macd']:.2f}")
    print(f"  MA Signal: {tech_signals['ma']:.2f}")
    print(f"  Overall: {tech_signals['overall']:.2f}")
    
    # Step 3: Train Predictive Models
    print("\n🤖 Step 3: Training predictive models...")
    X, y = collector.prepare_features(df)
    X_train, X_test, y_train, y_test = collector.split_data(X, y, train_size=0.8)
    
    # Use reduced epochs for faster demo
    config = MODEL_CONFIG.copy()
    config['lstm']['epochs'] = 20
    
    models = PredictiveModels(config=config)
    models.train(X_train, y_train, X_test, y_test)
    print("✅ Models trained successfully")
    
    # Display performance
    print("\nModel Performance:")
    perf_df = models.get_performance_summary()
    print(perf_df[['test_mae', 'test_r2', 'test_mape']].to_string())
    
    # Step 4: Make Predictions
    print("\n🔮 Step 4: Making predictions...")
    X_latest = X_test.tail(100)
    predictions = models.predict(X_latest)
    ensemble_pred = models.get_ensemble_prediction(predictions)
    confidence = models.get_prediction_confidence(predictions)
    
    current_price = df['Close'].iloc[-1]
    expected_return = ((ensemble_pred - current_price) / current_price) * 100
    
    print(f"\nCurrent Price: ${current_price:.2f}")
    print(f"Predicted Price: ${ensemble_pred:.2f}")
    print(f"Expected Return: {expected_return:+.2f}%")
    print(f"Confidence: {confidence*100:.1f}%")
    
    # Step 5: Sentiment Analysis
    print("\n💭 Step 5: Analyzing sentiment...")
    sentiment = SentimentAnalyzer(symbol)
    sentiment.fetch_news(num_articles=5)
    overall_sentiment = sentiment.get_overall_sentiment()
    sentiment_signal = sentiment.get_sentiment_signal()
    
    print(f"\nSentiment Analysis:")
    print(f"  Average Sentiment: {overall_sentiment['average_sentiment']:.2f}")
    print(f"  Positive Ratio: {overall_sentiment['positive_ratio']*100:.1f}%")
    print(f"  Negative Ratio: {overall_sentiment['negative_ratio']*100:.1f}%")
    print(f"  Sentiment Signal: {sentiment_signal:.2f}")
    
    # Step 6: Generate Trading Signal
    print("\n🎯 Step 6: Generating trading signal...")
    prediction_signal = (ensemble_pred - current_price) / current_price
    prediction_signal = max(-1, min(1, prediction_signal * 10))
    
    signal_gen = TradingSignals(weights=SIGNAL_WEIGHTS)
    signal_result = signal_gen.generate_signal(
        tech_signals, sentiment_signal, prediction_signal,
        current_price, ensemble_pred
    )
    
    print(f"\n{'='*60}")
    print(f"RECOMMENDATION: {signal_result['recommendation']}")
    print(f"{'='*60}")
    print(f"Signal Strength: {signal_result['signal']:.2f}")
    print(f"Confidence: {signal_result['confidence']*100:.1f}%")
    
    print(f"\nSignal Breakdown:")
    print(f"  Technical (40%): {signal_result['technical_signal']:.2f}")
    print(f"  Sentiment (40%): {signal_result['sentiment_signal']:.2f}")
    print(f"  Prediction (20%): {signal_result['prediction_signal']:.2f}")
    
    print(f"\nRisk Metrics:")
    risk = signal_result['risk_metrics']
    print(f"  Expected Return: {risk['expected_return_pct']:.2f}%")
    print(f"  Stop Loss: ${risk['stop_loss']:.2f}")
    print(f"  Take Profit: ${risk['take_profit']:.2f}")
    print(f"  Risk/Reward Ratio: {risk['risk_reward_ratio']:.2f}")
    
    # Position Sizing Example
    print(f"\nPosition Sizing (for $10,000 portfolio, 2% risk):")
    position = signal_gen.calculate_position_size(
        10000, 0.02, current_price, risk['stop_loss']
    )
    print(f"  Shares to Buy: {position['num_shares']}")
    print(f"  Position Value: ${position['position_value']:.2f}")
    print(f"  Portfolio %: {position['position_pct']:.2f}%")
    
    print(f"\n{'='*60}\n")
    
    return {
        'symbol': symbol,
        'current_price': current_price,
        'predicted_price': ensemble_pred,
        'recommendation': signal_result['recommendation'],
        'confidence': signal_result['confidence'],
        'expected_return': expected_return
    }


def compare_stocks(symbols: list, period: str = '1y'):
    """
    Compare multiple stocks
    
    Args:
        symbols: List of stock symbols
        period: Data period
    """
    print("\n" + "="*60)
    print("STOCK COMPARISON")
    print("="*60 + "\n")
    
    results = []
    
    for symbol in symbols:
        try:
            result = analyze_stock(symbol, period)
            results.append(result)
        except Exception as e:
            print(f"❌ Error analyzing {symbol}: {str(e)}\n")
    
    # Create comparison table
    if results:
        print("\n" + "="*60)
        print("COMPARISON SUMMARY")
        print("="*60 + "\n")
        
        comparison_df = pd.DataFrame(results)
        comparison_df = comparison_df.sort_values('expected_return', ascending=False)
        
        print(comparison_df.to_string(index=False))
        
        print("\n🏆 Best Opportunity:")
        best = comparison_df.iloc[0]
        print(f"  {best['symbol']}: {best['recommendation']} "
              f"(Expected Return: {best['expected_return']:+.2f}%, "
              f"Confidence: {best['confidence']*100:.1f}%)")


def main():
    """Main function"""
    print("\n" + "="*60)
    print("STOCK MARKET ANALYSIS - EXAMPLE USAGE")
    print("="*60)
    
    # Example 1: Analyze single stock
    print("\n📌 Example 1: Single Stock Analysis")
    analyze_stock('AAPL', '1y')
    
    # Example 2: Compare multiple stocks
    print("\n📌 Example 2: Compare Multiple Stocks")
    compare_stocks(['AAPL', 'GOOGL', 'MSFT'], '1y')
    
    print("\n✅ Analysis complete!")
    print("\n💡 Tip: Run 'streamlit run app.py' for interactive dashboard")


if __name__ == "__main__":
    main()
