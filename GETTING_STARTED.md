# Getting Started - Quick Setup Guide

## 🚀 5-Minute Setup

Follow these steps to get the Stock Market Analysis system running:

---

## Step 1: Verify Python Installation ✓

Open Command Prompt and check Python version:

```bash
python --version
```

**Required**: Python 3.8 or higher

If not installed, download from: https://www.python.org/downloads/

---

## Step 2: Run Setup Script ⚙️

Double-click `setup.bat` or run in Command Prompt:

```bash
setup.bat
```

This will:
- ✅ Create virtual environment
- ✅ Install all dependencies
- ✅ Verify installation

**Time**: 3-5 minutes

---

## Step 3: Start the Application 🎯

Double-click `run.bat` or run:

```bash
run.bat
```

The dashboard will automatically open in your browser at:
**http://localhost:8501**

---

## Step 4: Analyze Your First Stock 📈

### In the Dashboard:

1. **Enter Stock Symbol**
   - Type: `AAPL` (or any stock symbol)
   - Select period: `2y`
   - Click: **"🔄 Load Data"**

2. **Train Models**
   - Click: **"🤖 Train Models"**
   - Wait 2-3 minutes for training

3. **Explore Results**
   - Navigate through tabs:
     - 📈 Price Chart
     - 🤖 Predictions
     - 💭 Sentiment
     - 🎯 Trading Signals
     - 📊 Performance

---

## ✅ Success Checklist

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (via setup.bat)
- [ ] Application starts without errors
- [ ] Browser opens to localhost:8501
- [ ] Can load stock data
- [ ] Models train successfully
- [ ] Charts display correctly

---

## 🆘 Troubleshooting

### Problem: Python not found
**Solution**: Install Python from python.org and add to PATH

### Problem: Dependencies fail to install
**Solution**: 
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Problem: Port 8501 already in use
**Solution**:
```bash
streamlit run app.py --server.port 8502
```

### Problem: Models training is slow
**Solution**: 
- Use shorter data period (1y instead of 2y)
- Edit config.py and reduce LSTM epochs to 20

---

## 📚 Next Steps

After successful setup:

1. **Read Documentation**
   - Start with `README.md`
   - Check `USAGE_GUIDE.md` for detailed instructions

2. **Try Example Script**
   ```bash
   python example_usage.py
   ```

3. **Run Tests**
   ```bash
   pytest tests/ -v
   ```

4. **Explore Features**
   - Try different stocks
   - Adjust prediction timeframes
   - Toggle technical indicators
   - Use position sizing calculator

---

## 🎓 Learning Resources

### Included Documentation
- **README.md** - Project overview
- **USAGE_GUIDE.md** - Step-by-step guide
- **API_DOCUMENTATION.md** - Complete API reference
- **QUICK_REFERENCE.md** - Quick lookup
- **PROJECT_SUMMARY.md** - Feature summary

### Recommended Reading
- Technical Analysis basics
- Machine Learning for trading
- Risk management principles
- Stock market fundamentals

---

## 💡 Tips for Beginners

1. **Start Simple**
   - Begin with well-known stocks (AAPL, MSFT, GOOGL)
   - Use 1-year data period initially
   - Focus on understanding one indicator at a time

2. **Learn Gradually**
   - Master the Price Chart tab first
   - Then explore Predictions
   - Study Trading Signals carefully
   - Always check confidence scores

3. **Practice Risk Management**
   - Never risk more than 2% per trade
   - Always set stop-loss orders
   - Use the position sizing calculator
   - Diversify your portfolio

4. **Verify Results**
   - Compare predictions with actual prices
   - Track signal accuracy over time
   - Don't rely on single indicators
   - Consider multiple timeframes

---

## 🔧 Configuration

### Basic Configuration (config.py)

```python
# Adjust signal weights
SIGNAL_WEIGHTS = {
    'technical': 0.40,    # Technical indicators
    'sentiment': 0.40,    # News sentiment
    'prediction': 0.20    # ML predictions
}

# Adjust model parameters
MODEL_CONFIG = {
    'lstm': {
        'epochs': 50,     # Reduce for faster training
        'batch_size': 32
    }
}
```

---

## 📊 Popular Stock Symbols to Try

### Technology
- AAPL - Apple
- MSFT - Microsoft
- GOOGL - Google
- META - Meta/Facebook
- NVDA - NVIDIA
- TSLA - Tesla

### Finance
- JPM - JPMorgan Chase
- BAC - Bank of America
- V - Visa
- MA - Mastercard

### Consumer
- AMZN - Amazon
- WMT - Walmart
- DIS - Disney
- NKE - Nike

### Healthcare
- JNJ - Johnson & Johnson
- PFE - Pfizer
- UNH - UnitedHealth

---

## 🎯 Quick Commands Reference

```bash
# Setup
setup.bat

# Run application
run.bat

# Run example
python example_usage.py

# Run tests
pytest tests/ -v

# Manual start
streamlit run app.py

# Custom port
streamlit run app.py --server.port 8502
```

---

## ⚠️ Important Reminders

1. **This is for educational purposes only**
2. **Not financial advice**
3. **Always do your own research**
4. **Past performance ≠ future results**
5. **Consult financial advisors before investing**
6. **Never invest more than you can afford to lose**

---

## 🎉 You're Ready!

Everything is set up and ready to use. 

**Start analyzing stocks now!**

Run `run.bat` and begin your journey into data-driven stock analysis.

---

## 📞 Need Help?

1. Check `USAGE_GUIDE.md` for detailed instructions
2. Review `API_DOCUMENTATION.md` for technical details
3. See `QUICK_REFERENCE.md` for quick lookups
4. Run example scripts to see how it works

---

**Good luck with your stock analysis! 📈💰**

Remember: The best traders combine technical analysis, fundamental analysis, sentiment analysis, and solid risk management. This tool helps with the technical and sentiment aspects, but always consider the bigger picture!
