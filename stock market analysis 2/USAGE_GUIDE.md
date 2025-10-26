# Usage Guide

## Quick Start Guide

This guide will walk you through using the Stock Market Analysis system step by step.

---

## Table of Contents

1. [Installation](#installation)
2. [First Time Setup](#first-time-setup)
3. [Running the Application](#running-the-application)
4. [Using the Dashboard](#using-the-dashboard)
5. [Understanding the Results](#understanding-the-results)
6. [Advanced Usage](#advanced-usage)
7. [Tips and Best Practices](#tips-and-best-practices)
8. [Troubleshooting](#troubleshooting)

---

## Installation

### Step 1: Install Python

Ensure you have Python 3.8 or higher installed:

```bash
python --version
```

If not installed, download from [python.org](https://www.python.org/downloads/)

### Step 2: Install Dependencies

Navigate to the project directory and install required packages:

```bash
cd "e:\stock market analysis 2"
pip install -r requirements.txt
```

**Note:** This may take several minutes as it installs TensorFlow and other large packages.

---

## First Time Setup

### Verify Installation

Test that all modules can be imported:

```bash
python -c "import pandas, numpy, yfinance, sklearn, tensorflow, streamlit; print('All packages installed successfully!')"
```

### Optional: Create Virtual Environment

For isolated package management:

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

---

## Running the Application

### Start the Streamlit App

```bash
streamlit run app.py
```

The application will automatically open in your default browser at `http://localhost:8501`

### Alternative Port

If port 8501 is in use:

```bash
streamlit run app.py --server.port 8502
```

---

## Using the Dashboard

### Step 1: Enter Stock Symbol

1. In the **sidebar**, enter a stock ticker symbol (e.g., AAPL, GOOGL, MSFT)
2. Select the **data period** (1y, 2y, 5y, or max)
3. Click **"🔄 Load Data"**

**Popular Stock Symbols:**
- **AAPL** - Apple Inc.
- **GOOGL** - Alphabet (Google)
- **MSFT** - Microsoft
- **TSLA** - Tesla
- **AMZN** - Amazon
- **META** - Meta (Facebook)
- **NVDA** - NVIDIA
- **JPM** - JPMorgan Chase
- **V** - Visa
- **WMT** - Walmart

### Step 2: Train Models

After data loads successfully:

1. Click **"🤖 Train Models"** in the sidebar
2. Wait for training to complete (2-5 minutes)
3. You'll see a success message when done

**Note:** Training only needs to be done once per session unless you load new data.

### Step 3: Configure Chart Display

Toggle technical indicators in the sidebar:
- ✅ **Moving Averages** - Shows SMA 20, 50, 200
- ✅ **Bollinger Bands** - Shows upper/lower bands
- ✅ **Volume** - Shows volume bars
- ✅ **RSI** - Shows RSI indicator
- ✅ **MACD** - Shows MACD histogram

### Step 4: Explore Tabs

Navigate through the five main tabs:

#### 📈 Price Chart
- Interactive candlestick chart
- Technical indicators overlay
- Zoom and pan functionality
- Hover for detailed information

#### 🤖 Predictions
- Ensemble prediction
- Individual model predictions
- Model performance metrics
- Confidence scores

#### 💭 Sentiment
- News sentiment analysis
- Sentiment distribution
- Recent headlines
- Overall sentiment score

#### 🎯 Trading Signals
- Buy/Sell/Hold recommendation
- Signal breakdown
- Risk metrics
- Position sizing calculator

#### 📊 Performance
- Historical returns
- Volatility analysis
- Sharpe ratio
- Return distribution

---

## Understanding the Results

### Price Chart Interpretation

**Candlesticks:**
- **Green** = Price increased (Close > Open)
- **Red** = Price decreased (Close < Open)

**Moving Averages:**
- **Blue (SMA 20)** = Short-term trend
- **Orange (SMA 50)** = Medium-term trend
- **Purple (SMA 200)** = Long-term trend

**Bollinger Bands:**
- Price near **upper band** = potentially overbought
- Price near **lower band** = potentially oversold

**RSI (Relative Strength Index):**
- **Above 70** = Overbought (potential sell signal)
- **Below 30** = Oversold (potential buy signal)
- **50** = Neutral

**MACD:**
- **Histogram above zero** = Bullish momentum
- **Histogram below zero** = Bearish momentum
- **MACD crosses signal line** = Potential trend change

### Prediction Interpretation

**Ensemble Prediction:**
- Weighted average of all models
- Most reliable prediction
- Check confidence score (>70% is good)

**Model Agreement:**
- High confidence = Models agree
- Low confidence = Models disagree (be cautious)

**Expected Return:**
- Positive = Price expected to rise
- Negative = Price expected to fall
- Consider magnitude and confidence

### Sentiment Interpretation

**Average Sentiment:**
- **Positive (>0.1)** = Bullish news sentiment
- **Negative (<-0.1)** = Bearish news sentiment
- **Neutral (-0.1 to 0.1)** = Mixed sentiment

**Sentiment Distribution:**
- High positive ratio = Strong bullish sentiment
- High negative ratio = Strong bearish sentiment

### Trading Signal Interpretation

**Recommendations:**
- **STRONG BUY** = Signal > 0.3 (Very bullish)
- **BUY** = Signal 0.1 to 0.3 (Bullish)
- **HOLD** = Signal -0.1 to 0.1 (Neutral)
- **SELL** = Signal -0.3 to -0.1 (Bearish)
- **STRONG SELL** = Signal < -0.3 (Very bearish)

**Signal Components:**
- **Technical (40%)** = Based on indicators
- **Sentiment (40%)** = Based on news
- **Prediction (20%)** = Based on ML models

**Risk Metrics:**
- **Stop Loss** = Exit price if trade goes wrong
- **Take Profit** = Target price for profit
- **Risk/Reward** = Ratio of potential gain to loss (>2 is good)

---

## Advanced Usage

### Customizing Prediction Period

Adjust the **"Prediction Days Ahead"** slider (1-30 days) to:
- **1-5 days** = Short-term trading
- **5-15 days** = Swing trading
- **15-30 days** = Position trading

### Position Sizing

In the **Trading Signals** tab:

1. Enter your **Portfolio Value**
2. Set **Risk Per Trade** (1-2% recommended)
3. System calculates:
   - Number of shares to buy
   - Total position value
   - Portfolio percentage

**Example:**
- Portfolio: $10,000
- Risk: 2% ($200)
- Current Price: $150
- Stop Loss: $142.50
- Risk per share: $7.50
- **Shares to buy: 26** ($200 / $7.50)

### Comparing Multiple Stocks

To compare stocks:

1. Analyze first stock and note metrics
2. Load second stock
3. Compare:
   - Prediction confidence
   - Signal strength
   - Risk/reward ratios
   - Volatility

### Programmatic Usage

Use modules directly in Python scripts:

```python
from data_collector import DataCollector
from technical_indicators import TechnicalIndicators

# Analyze multiple stocks
symbols = ['AAPL', 'GOOGL', 'MSFT']

for symbol in symbols:
    collector = DataCollector(symbol, '1y')
    df = collector.fetch_data()
    df = TechnicalIndicators.calculate_all(df)
    
    signals = TechnicalIndicators.get_signal_strength(df)
    print(f"{symbol}: {signals['overall']:.2f}")
```

---

## Tips and Best Practices

### Data Selection

✅ **DO:**
- Use at least 1 year of data for training
- Use 2 years for better model performance
- Check data quality after loading

❌ **DON'T:**
- Use less than 6 months of data
- Mix different stock symbols
- Ignore data loading errors

### Model Training

✅ **DO:**
- Train models after loading new data
- Wait for training to complete
- Check performance metrics

❌ **DON'T:**
- Skip model training
- Interrupt training process
- Ignore low R² scores (<0.5)

### Signal Interpretation

✅ **DO:**
- Consider all three signal components
- Check confidence scores
- Look at multiple timeframes
- Verify with fundamental analysis

❌ **DON'T:**
- Rely solely on one signal type
- Ignore low confidence warnings
- Trade based on single indicator
- Skip risk management

### Risk Management

✅ **DO:**
- Always set stop-loss orders
- Risk only 1-2% per trade
- Diversify across stocks
- Use position sizing calculator

❌ **DON'T:**
- Risk more than 5% per trade
- Ignore stop-loss recommendations
- Put all capital in one stock
- Trade without a plan

### Performance Monitoring

✅ **DO:**
- Review model performance regularly
- Compare predictions to actual prices
- Track signal accuracy
- Adjust strategy based on results

❌ **DON'T:**
- Assume models are always accurate
- Ignore changing market conditions
- Overtrade based on signals
- Forget past performance ≠ future results

---

## Troubleshooting

### Issue: Data Won't Load

**Symptoms:**
- Error message when clicking "Load Data"
- "No data found" error

**Solutions:**
1. Check internet connection
2. Verify stock symbol is correct
3. Try a different time period
4. Check if market is open (for very recent data)

**Example:**
```
❌ APPL (typo)
✅ AAPL (correct)
```

### Issue: Model Training Fails

**Symptoms:**
- Training hangs or crashes
- Out of memory error

**Solutions:**
1. Reduce data period (use 1y instead of 5y)
2. Close other applications
3. Reduce LSTM epochs in config.py:
```python
'lstm': {
    'epochs': 20,  # Reduced from 50
}
```

### Issue: Slow Performance

**Symptoms:**
- App is slow or unresponsive
- Charts take long to load

**Solutions:**
1. Reduce data period
2. Disable some technical indicators
3. Close and restart the app
4. Clear browser cache

### Issue: Predictions Seem Inaccurate

**Symptoms:**
- Low confidence scores
- Large prediction errors
- Negative R² scores

**Possible Causes:**
1. Insufficient training data
2. High market volatility
3. Recent major news/events
4. Model overfitting

**Solutions:**
1. Use more historical data (2y+)
2. Check sentiment analysis
3. Consider market conditions
4. Retrain with fresh data

### Issue: Charts Not Displaying

**Symptoms:**
- Blank chart areas
- "Error rendering chart" message

**Solutions:**
1. Refresh the browser page
2. Check browser console for errors
3. Try a different browser
4. Ensure Plotly is installed: `pip install plotly`

### Issue: Import Errors

**Symptoms:**
- "ModuleNotFoundError" when starting app

**Solutions:**
```bash
# Reinstall all dependencies
pip install -r requirements.txt --upgrade

# Or install specific package
pip install tensorflow
pip install streamlit
```

---

## Example Workflows

### Workflow 1: Day Trading

**Goal:** Find short-term trading opportunities

1. Load stock with 1-year data
2. Train models
3. Set prediction to 1-3 days
4. Check technical indicators:
   - Look for RSI extremes
   - Check MACD crossovers
5. Verify with sentiment
6. Use tight stop-loss (2-3%)

### Workflow 2: Swing Trading

**Goal:** Hold positions for weeks

1. Load stock with 2-year data
2. Train models
3. Set prediction to 5-15 days
4. Focus on:
   - Moving average trends
   - Bollinger Band positions
   - Overall signal strength
5. Use wider stop-loss (5-7%)

### Workflow 3: Long-term Investing

**Goal:** Identify quality stocks for months

1. Load stock with 5-year data
2. Train models
3. Set prediction to 30 days
4. Analyze:
   - Long-term trends (SMA 200)
   - Fundamental metrics (P/E ratio)
   - Sentiment trends
5. Focus on strong companies with positive signals

### Workflow 4: Risk Assessment

**Goal:** Evaluate risk before investing

1. Load and analyze stock
2. Check:
   - Volatility (Performance tab)
   - Beta (stock info)
   - Sharpe ratio
3. Review risk metrics:
   - Stop loss distance
   - Risk/reward ratio
4. Use position sizing calculator
5. Only invest if risk/reward > 2

---

## Keyboard Shortcuts

When using the Streamlit app:

- **R** = Rerun the app
- **C** = Clear cache
- **Ctrl + Shift + R** = Hard refresh
- **F11** = Fullscreen mode

---

## Getting Help

### Resources

1. **README.md** - Overview and installation
2. **API_DOCUMENTATION.md** - Detailed API reference
3. **This guide** - Usage instructions

### Common Questions

**Q: How accurate are the predictions?**
A: Accuracy varies by stock and market conditions. Check R² scores and confidence levels. Typical R² scores: 0.6-0.8.

**Q: Can I use this for crypto or forex?**
A: Currently designed for stocks. Would need modifications for other assets.

**Q: How often should I retrain models?**
A: Retrain when loading new data or weekly for active trading.

**Q: Is this suitable for beginners?**
A: Yes, but learn basics of technical analysis and risk management first.

**Q: Can I automate trading with this?**
A: System provides signals, but doesn't execute trades. You must trade manually.

---

## Next Steps

After mastering the basics:

1. **Experiment** with different stocks and timeframes
2. **Track** your signal accuracy over time
3. **Learn** more about technical analysis
4. **Customize** config.py for your strategy
5. **Backtest** signals against historical data
6. **Paper trade** before using real money

---

## Disclaimer

⚠️ **Important:** This tool is for educational purposes only.

- Not financial advice
- Past performance ≠ future results
- Always do your own research
- Consult financial advisors
- Never invest more than you can afford to lose

---

**Happy Analyzing! 📈**

Remember: The best traders combine technical analysis, fundamental analysis, and risk management. This tool helps with technical analysis, but you should always consider the bigger picture.
