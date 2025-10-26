"""
Sentiment Analysis Module
Analyzes news sentiment for stocks
"""

import requests
from bs4 import BeautifulSoup
from textblob import TextBlob
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict
import logging
import time

logger = logging.getLogger(__name__)


class SentimentAnalyzer:
    """Analyzes sentiment from news articles"""
    
    def __init__(self, symbol: str):
        """
        Initialize sentiment analyzer
        
        Args:
            symbol: Stock ticker symbol
        """
        self.symbol = symbol.upper()
        self.articles = []
        
    def fetch_news(self, num_articles: int = 10) -> List[Dict]:
        """
        Fetch news articles for the stock
        
        Args:
            num_articles: Number of articles to fetch
            
        Returns:
            List of article dictionaries
        """
        articles = []
        
        try:
            # Fetch from Yahoo Finance
            articles.extend(self._fetch_yahoo_finance_news(num_articles))
            
            # Fetch from other sources (can be extended)
            # articles.extend(self._fetch_marketwatch_news(num_articles))
            
            self.articles = articles[:num_articles]
            logger.info(f"Fetched {len(self.articles)} news articles")
            
        except Exception as e:
            logger.error(f"Error fetching news: {str(e)}")
        
        return self.articles
    
    def _fetch_yahoo_finance_news(self, num_articles: int) -> List[Dict]:
        """Fetch news from Yahoo Finance"""
        articles = []
        
        try:
            url = f"https://finance.yahoo.com/quote/{self.symbol}/news"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Find news articles (structure may vary)
                news_items = soup.find_all('h3', limit=num_articles)
                
                for item in news_items:
                    try:
                        title = item.get_text().strip()
                        if title:
                            articles.append({
                                'title': title,
                                'source': 'Yahoo Finance',
                                'date': datetime.now(),
                                'text': title  # Using title as text for sentiment
                            })
                    except Exception as e:
                        continue
            
        except Exception as e:
            logger.warning(f"Yahoo Finance fetch error: {str(e)}")
        
        # If no articles found, create sample articles for demonstration
        if not articles:
            articles = self._generate_sample_news()
        
        return articles
    
    def _generate_sample_news(self) -> List[Dict]:
        """Generate sample news for demonstration"""
        sample_titles = [
            f"{self.symbol} shows strong quarterly earnings, beating expectations",
            f"Analysts upgrade {self.symbol} stock rating amid positive outlook",
            f"{self.symbol} announces new product line expansion",
            f"Market volatility affects {self.symbol} trading volume",
            f"{self.symbol} CEO discusses future growth strategies"
        ]
        
        articles = []
        for title in sample_titles:
            articles.append({
                'title': title,
                'source': 'Sample News',
                'date': datetime.now(),
                'text': title
            })
        
        return articles
    
    def analyze_sentiment(self, text: str) -> Dict[str, float]:
        """
        Analyze sentiment of text
        
        Args:
            text: Text to analyze
            
        Returns:
            Dictionary with sentiment scores
        """
        try:
            blob = TextBlob(text)
            sentiment = blob.sentiment
            
            return {
                'polarity': sentiment.polarity,  # -1 to 1
                'subjectivity': sentiment.subjectivity,  # 0 to 1
                'sentiment_score': self._convert_to_score(sentiment.polarity)
            }
        except Exception as e:
            logger.error(f"Sentiment analysis error: {str(e)}")
            return {'polarity': 0, 'subjectivity': 0, 'sentiment_score': 0}
    
    def _convert_to_score(self, polarity: float) -> float:
        """
        Convert polarity to sentiment score (-1 to 1)
        
        Args:
            polarity: TextBlob polarity score
            
        Returns:
            Normalized sentiment score
        """
        # Polarity is already -1 to 1, but we can adjust the scale
        return polarity
    
    def get_overall_sentiment(self) -> Dict[str, float]:
        """
        Get overall sentiment from all articles
        
        Returns:
            Dictionary with aggregated sentiment metrics
        """
        if not self.articles:
            self.fetch_news()
        
        if not self.articles:
            return {
                'average_sentiment': 0,
                'positive_ratio': 0,
                'negative_ratio': 0,
                'neutral_ratio': 0,
                'sentiment_strength': 0,
                'num_articles': 0
            }
        
        sentiments = []
        positive_count = 0
        negative_count = 0
        neutral_count = 0
        
        for article in self.articles:
            sentiment = self.analyze_sentiment(article['text'])
            sentiments.append(sentiment['sentiment_score'])
            
            if sentiment['sentiment_score'] > 0.1:
                positive_count += 1
            elif sentiment['sentiment_score'] < -0.1:
                negative_count += 1
            else:
                neutral_count += 1
        
        total = len(sentiments)
        
        return {
            'average_sentiment': sum(sentiments) / total if total > 0 else 0,
            'positive_ratio': positive_count / total if total > 0 else 0,
            'negative_ratio': negative_count / total if total > 0 else 0,
            'neutral_ratio': neutral_count / total if total > 0 else 0,
            'sentiment_strength': abs(sum(sentiments) / total) if total > 0 else 0,
            'num_articles': total
        }
    
    def get_sentiment_signal(self) -> float:
        """
        Get sentiment signal for trading (-1 to 1)
        
        Returns:
            Sentiment signal value
        """
        overall = self.get_overall_sentiment()
        
        # Weight by strength and average sentiment
        signal = overall['average_sentiment'] * (1 + overall['sentiment_strength'])
        
        # Clip to -1, 1 range
        signal = max(-1, min(1, signal))
        
        return signal
    
    def get_sentiment_summary(self) -> pd.DataFrame:
        """
        Get sentiment summary as DataFrame
        
        Returns:
            DataFrame with article sentiments
        """
        if not self.articles:
            self.fetch_news()
        
        data = []
        for article in self.articles:
            sentiment = self.analyze_sentiment(article['text'])
            data.append({
                'Title': article['title'][:80] + '...' if len(article['title']) > 80 else article['title'],
                'Source': article['source'],
                'Sentiment': 'Positive' if sentiment['sentiment_score'] > 0.1 else 
                            'Negative' if sentiment['sentiment_score'] < -0.1 else 'Neutral',
                'Score': round(sentiment['sentiment_score'], 3),
                'Polarity': round(sentiment['polarity'], 3)
            })
        
        return pd.DataFrame(data)
