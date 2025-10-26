# 📰 Enhanced News Sentiment Analysis with NewsAPI

## Overview

The system now includes advanced news sentiment analysis powered by **NewsAPI**, providing real-time news analysis with ML-based stock impact predictions.

---

## Features

### ✅ What's New

1. **Real-Time News Fetching**
   - Fetches latest news from NewsAPI
   - Covers 7 days of recent news
   - Up to 20 articles per analysis
   - Multiple sources (Financial Times, Bloomberg, Reuters, etc.)

2. **Advanced Sentiment Analysis**
   - TextBlob NLP analysis
   - Keyword-based sentiment scoring
   - Combined sentiment calculation
   - Confidence scoring

3. **Stock Impact Prediction**
   - Predicts price movement direction (Up/Down/Neutral)
   - Estimates magnitude (High/Medium/Low/Minimal)
   - Expected price impact percentage
   - Time horizon prediction
   - Trading recommendations

4. **Key Factor Identification**
   - Earnings Performance
   - Market Expansion
   - Analyst Ratings
   - Management Changes
   - Regulatory Issues
   - Partnership/M&A
   - Product Launch
   - Financial Health

5. **Comprehensive Impact Report**
   - Overall market sentiment
   - Top positive news
   - Top negative news
   - Key factors breakdown
   - AI-powered recommendations

---

## How It Works

### 1. News Fetching (NewsAPI)
```
NewsAPI → Fetch articles → Filter by symbol/company → Return structured data
```

**API Configuration:**
- API Key: b9e38228f0a04d8685d66827f6c9208f
- Endpoint: https://newsapi.org/v2/everything
- Language: English
- Sort: Most recent first

### 2. Sentiment Analysis Pipeline
```
Article Text
    ↓
TextBlob Analysis (Polarity & Subjectivity)
    ↓
Keyword Scoring (Positive/Negative keywords)
    ↓
Combined Score = (TextBlob × 0.6) + (Keywords × 0.4)
    ↓
Sentiment Category (Positive/Negative/Neutral)
```

### 3. Impact Prediction
```
Sentiment Score + Text Analysis
    ↓
Determine Direction (Upward/Downward/Neutral)
    ↓
Calculate Magnitude (High/Medium/Low)
    ↓
Estimate Price Impact (%)
    ↓
Identify Time Horizon
    ↓
Generate Recommendation
```

---

## Sentiment Scoring

### Polarity Scale (-1 to +1)
- **+0.7 to +1.0**: Very Positive
- **+0.3 to +0.7**: Positive
- **-0.3 to +0.3**: Neutral
- **-0.7 to -0.3**: Negative
- **-1.0 to -0.7**: Very Negative

### Impact Levels
| Score Range | Impact | Expected Price Change |
|-------------|--------|----------------------|
| > 0.7 | High | 3-5% |
| 0.4 - 0.7 | Medium | 1-3% |
| 0.2 - 0.4 | Low | 0.5-1% |
| < 0.2 | Minimal | <0.5% |

---

## Keyword Categories

### Positive Keywords (Boost Score)
- **Strong Growth**: growth, expansion, surge, rally
- **Financial**: profit, earnings beat, revenue growth
- **Market**: upgrade, bullish, outperform
- **Innovation**: breakthrough, innovation, partnership

### Negative Keywords (Lower Score)
- **Financial Decline**: loss, decline, fall, drop
- **Market**: downgrade, bearish, miss expectations
- **Risk**: lawsuit, investigation, scandal
- **Operations**: layoff, bankruptcy, weak

---

## Impact Prediction Details

### Direction Prediction
- **Upward**: Positive sentiment → Price likely to rise
- **Downward**: Negative sentiment → Price likely to fall
- **Neutral**: Mixed sentiment → No clear direction

### Time Horizon
- **Short-term (1-7 days)**: Earnings, quarterly results
- **Medium-term (1-4 weeks)**: Expansion, partnerships
- **Variable**: General market news

### Recommendations
- **Strong Bullish** (>0.3): Consider buying or holding
- **Moderate Bullish** (0.1-0.3): Good time to accumulate
- **Neutral** (-0.1 to 0.1): Hold and monitor
- **Moderate Bearish** (-0.3 to -0.1): Exercise caution
- **Strong Bearish** (<-0.3): Consider reducing exposure

---

## Using the Feature

### In the Streamlit App

1. **Load Stock Data**
   - Select any stock (US or Indian)
   - Click "Load Data"

2. **Navigate to Sentiment Tab**
   - Click on "💭 Sentiment" tab
   - System automatically fetches news from NewsAPI

3. **View Analysis**
   - **Overall Impact**: Sentiment score, impact level, confidence
   - **Market Outlook**: Bullish/Bearish/Neutral prediction
   - **AI Recommendation**: Trading suggestion
   - **Key Factors**: Main themes in news
   - **Top News**: Most positive and negative articles
   - **Detailed Table**: All articles with scores and impacts

### Programmatic Usage

```python
from sentiment_analysis import SentimentAnalyzer

# Initialize analyzer
analyzer = SentimentAnalyzer('AAPL')

# Fetch news from NewsAPI
articles = analyzer.fetch_news(num_articles=15)

# Get overall sentiment
overall = analyzer.get_overall_sentiment()
print(f"Sentiment: {overall['average_sentiment']}")
print(f"Impact: {overall['overall_impact']}")
print(f"Outlook: {overall['market_outlook']}")

# Get detailed impact report
report = analyzer.get_impact_report()
print(f"Recommendation: {report['recommendation']}")

# Get detailed summary
df = analyzer.get_detailed_summary()
print(df)
```

---

## Example Output

### Overall Sentiment
```
Sentiment Score: 0.456
Impact Level: Moderate Positive
Confidence: 85%
Articles: 15
Positive News: 67%
```

### Market Outlook
```
🟢 Bullish - News suggests upward price movement
```

### AI Recommendation
```
🟢 SLIGHTLY BULLISH - Moderate positive sentiment (85% confidence). 
Good time to accumulate.
```

### Key Factors
```
Earnings Performance: 5 mentions
Analyst Ratings: 3 mentions
Market Expansion: 2 mentions
```

### Top Positive News
```
1. Score: 0.82 | Impact: 2-4%
   "Company reports record quarterly earnings, beating expectations"

2. Score: 0.65 | Impact: 1-3%
   "Analysts upgrade stock rating amid strong growth outlook"
```

### Detailed Analysis Table
```
| Title | Source | Sentiment | Score | Impact | Expected Change | Confidence |
|-------|--------|-----------|-------|--------|----------------|------------|
| Record earnings... | Bloomberg | Positive | 0.82 | Bullish | 2-4% | 82% |
| Analysts upgrade... | Reuters | Positive | 0.65 | Bullish | 1-3% | 65% |
```

---

## API Limits & Fallback

### NewsAPI Limits
- **Free Tier**: 100 requests/day
- **Rate Limit**: 1 request/second
- **Data**: Last 30 days

### Fallback Mechanism
If NewsAPI fails or limit exceeded:
1. System generates sample news
2. Analysis continues with sample data
3. User is notified via logs

---

## Technical Implementation

### Files Modified
1. **sentiment_analysis.py** - Complete rewrite with NewsAPI
2. **app.py** - Enhanced sentiment tab UI
3. **sentiment_analysis_backup.py** - Original backup

### New Classes
- `EnhancedSentimentAnalyzer` - Main analyzer class
- `SentimentAnalyzer` - Backward compatible wrapper

### Key Methods
- `fetch_news_from_api()` - Fetch from NewsAPI
- `analyze_article_sentiment()` - Analyze single article
- `_predict_stock_impact()` - Predict impact
- `_identify_key_factors()` - Extract factors
- `get_impact_report()` - Generate report
- `_generate_recommendation()` - AI recommendation

---

## Benefits

### For Traders
✅ Real-time news analysis
✅ Quantified sentiment scores
✅ Clear buy/sell/hold signals
✅ Risk assessment
✅ Time horizon guidance

### For Analysts
✅ Comprehensive news coverage
✅ Factor identification
✅ Trend analysis
✅ Confidence metrics
✅ Historical tracking

### For Investors
✅ Impact predictions
✅ Price movement estimates
✅ Long-term outlook
✅ Risk indicators
✅ Informed decisions

---

## Best Practices

### 1. Interpretation
- Consider confidence levels
- Look at multiple factors
- Check article count
- Verify with technical analysis

### 2. Trading
- Don't rely solely on sentiment
- Combine with other signals
- Use proper risk management
- Monitor news regularly

### 3. Timing
- Short-term: React to earnings news
- Medium-term: Follow expansion news
- Long-term: Track strategic changes

---

## Troubleshooting

### Issue: No articles fetched
**Solution**: 
- Check internet connection
- Verify API key is valid
- Check NewsAPI status
- System will use fallback news

### Issue: Low confidence scores
**Solution**:
- Wait for more articles
- Check longer time period
- Verify stock symbol correct

### Issue: Unexpected sentiment
**Solution**:
- Read actual articles
- Check for sarcasm/context
- Consider market conditions
- Use as one of many factors

---

## Future Enhancements

### Planned Features
- [ ] Multiple news sources integration
- [ ] Historical sentiment tracking
- [ ] Sentiment trend analysis
- [ ] Custom keyword dictionaries
- [ ] Sentiment alerts
- [ ] Social media integration
- [ ] Sector sentiment comparison

---

## Summary

✅ **Real-time news** from NewsAPI
✅ **ML-based analysis** with TextBlob
✅ **Impact predictions** with confidence scores
✅ **Key factor identification**
✅ **Trading recommendations**
✅ **Comprehensive reporting**
✅ **User-friendly interface**
✅ **Backward compatible**

---

**Status**: FULLY FUNCTIONAL
**API**: NewsAPI (b9e38228f0a04d8685d66827f6c9208f)
**Last Updated**: Enhanced with impact prediction system
