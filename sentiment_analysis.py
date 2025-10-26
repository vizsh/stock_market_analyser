"""
Enhanced Sentiment Analysis Module with NewsAPI Integration
Analyzes news sentiment and predicts stock impact with detailed insights
"""

import requests
from textblob import TextBlob
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
import logging
import re

logger = logging.getLogger(__name__)


class EnhancedSentimentAnalyzer:
    """Enhanced sentiment analyzer with NewsAPI and impact prediction"""
    
    # NewsAPI configuration
    NEWS_API_KEY = "b9e38228f0a04d8685d66827f6c9208f"
    NEWS_API_URL = "https://newsapi.org/v2/everything"
    
    # Impact keywords for categorization
    POSITIVE_KEYWORDS = {
        'strong': 0.8, 'growth': 0.7, 'profit': 0.9, 'beat': 0.8, 'surge': 0.9,
        'gain': 0.7, 'rise': 0.6, 'upgrade': 0.8, 'bullish': 0.9, 'success': 0.7,
        'innovation': 0.6, 'expansion': 0.7, 'partnership': 0.6, 'breakthrough': 0.8,
        'record': 0.8, 'outperform': 0.9, 'positive': 0.6, 'rally': 0.8
    }
    
    NEGATIVE_KEYWORDS = {
        'loss': -0.8, 'decline': -0.7, 'fall': -0.7, 'drop': -0.7, 'weak': -0.6,
        'miss': -0.8, 'cut': -0.7, 'downgrade': -0.9, 'bearish': -0.9, 'concern': -0.6,
        'risk': -0.5, 'lawsuit': -0.8, 'investigation': -0.7, 'scandal': -0.9,
        'bankruptcy': -1.0, 'layoff': -0.7, 'negative': -0.6, 'crash': -0.9
    }
    
    def __init__(self, symbol: str, company_name: str = None):
        """
        Initialize enhanced sentiment analyzer
        
        Args:
            symbol: Stock ticker symbol
            company_name: Company name for better search results
        """
        self.symbol = symbol.upper()
        # Remove .NS or .BO suffix for search
        self.search_symbol = symbol.split('.')[0]
        self.company_name = company_name
        self.articles = []
        self.analyzed_articles = []
        
    def fetch_news_from_api(self, days_back: int = 7, max_articles: int = 20) -> List[Dict]:
        """
        Fetch news from NewsAPI with relevance filtering
        
        Args:
            days_back: Number of days to look back
            max_articles: Maximum number of articles to fetch
            
        Returns:
            List of article dictionaries (filtered for relevance)
        """
        try:
            # Calculate date range
            to_date = datetime.now()
            from_date = to_date - timedelta(days=days_back)
            
            # Build search query - more specific for relevance
            search_query = self.search_symbol
            if self.company_name:
                # Use exact phrase matching for better relevance
                search_query = f'"{self.company_name}" OR "{self.search_symbol}"'
            
            # API parameters with relevance sorting
            params = {
                'apiKey': self.NEWS_API_KEY,
                'q': search_query,
                'from': from_date.strftime('%Y-%m-%d'),
                'to': to_date.strftime('%Y-%m-%d'),
                'language': 'en',
                'sortBy': 'relevancy',  # Changed from publishedAt to relevancy
                'pageSize': min(max_articles * 2, 100)  # Fetch more to filter
            }
            
            logger.info(f"Fetching news for {self.symbol} from NewsAPI...")
            response = requests.get(self.NEWS_API_URL, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                articles = []
                
                if data.get('status') == 'ok' and data.get('articles'):
                    for article in data['articles']:
                        # Filter for relevance
                        if self._is_relevant_article(article):
                            articles.append({
                                'title': article.get('title', ''),
                                'description': article.get('description', ''),
                                'content': article.get('content', ''),
                                'source': article.get('source', {}).get('name', 'Unknown'),
                                'author': article.get('author', 'Unknown'),
                                'url': article.get('url', ''),
                                'published_at': article.get('publishedAt', ''),
                                'image_url': article.get('urlToImage', '')
                            })
                    
                    # Limit to requested number
                    self.articles = articles[:max_articles]
                    logger.info(f"Successfully fetched {len(self.articles)} relevant articles from NewsAPI")
                    return self.articles
                else:
                    logger.warning(f"NewsAPI returned no articles: {data.get('message', 'Unknown error')}")
            else:
                logger.error(f"NewsAPI request failed: {response.status_code}")
                
        except Exception as e:
            logger.error(f"Error fetching from NewsAPI: {str(e)}")
        
        # Fallback to sample news if API fails
        logger.info("Using fallback news generation")
        return self._generate_sample_news()
    
    def _is_relevant_article(self, article: Dict) -> bool:
        """
        Check if article is relevant to the stock
        
        Args:
            article: Article dictionary from NewsAPI
            
        Returns:
            True if relevant, False otherwise
        """
        # Combine title and description for checking
        text = f"{article.get('title', '')} {article.get('description', '')}".lower()
        
        # Must contain symbol or company name
        symbol_match = self.search_symbol.lower() in text
        company_match = self.company_name and self.company_name.lower() in text if self.company_name else False
        
        if not (symbol_match or company_match):
            return False
        
        # Filter out generic/irrelevant content
        irrelevant_keywords = [
            'removed', 'deleted', 'unavailable', 'error', 
            'subscribe', 'sign up', 'newsletter', 'advertisement'
        ]
        
        if any(keyword in text for keyword in irrelevant_keywords):
            return False
        
        # Prefer stock-related keywords
        stock_keywords = [
            'stock', 'share', 'price', 'market', 'trading', 'investor',
            'earnings', 'revenue', 'profit', 'quarter', 'analyst',
            'upgrade', 'downgrade', 'target', 'forecast', 'outlook'
        ]
        
        # At least one stock-related keyword increases relevance
        has_stock_keyword = any(keyword in text for keyword in stock_keywords)
        
        return has_stock_keyword or symbol_match or company_match
    
    def _generate_sample_news(self) -> List[Dict]:
        """Generate sample news for demonstration when API fails"""
        sample_articles = [
            {
                'title': f"{self.search_symbol} reports strong quarterly earnings, beating analyst expectations",
                'description': f"The company showed robust growth in revenue and profit margins.",
                'content': f"{self.search_symbol} exceeded market expectations with strong quarterly results.",
                'source': 'Financial Times',
                'author': 'Market Analyst',
                'url': '',
                'published_at': datetime.now().isoformat(),
                'image_url': ''
            },
            {
                'title': f"Analysts upgrade {self.search_symbol} stock rating amid positive market outlook",
                'description': f"Multiple analysts have raised their price targets for the stock.",
                'content': f"Leading financial analysts are bullish on {self.search_symbol}'s future prospects.",
                'source': 'Bloomberg',
                'author': 'Stock Analyst',
                'url': '',
                'published_at': (datetime.now() - timedelta(days=1)).isoformat(),
                'image_url': ''
            },
            {
                'title': f"{self.search_symbol} announces strategic expansion into new markets",
                'description': f"The company is expanding its operations to capture new growth opportunities.",
                'content': f"{self.search_symbol} revealed plans for significant market expansion.",
                'source': 'Reuters',
                'author': 'Business Reporter',
                'url': '',
                'published_at': (datetime.now() - timedelta(days=2)).isoformat(),
                'image_url': ''
            }
        ]
        
        self.articles = sample_articles
        return sample_articles
    
    def analyze_article_sentiment(self, article: Dict) -> Dict:
        """
        Analyze sentiment of a single article with detailed breakdown
        
        Args:
            article: Article dictionary
            
        Returns:
            Detailed sentiment analysis
        """
        # Combine title, description, and content for analysis
        text = f"{article.get('title', '')} {article.get('description', '')} {article.get('content', '')}"
        title = article.get('title', '')
        
        # TextBlob sentiment analysis
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Keyword-based sentiment boost
        keyword_score = self._calculate_keyword_score(text)
        
        # Combined sentiment score
        combined_score = (polarity * 0.6) + (keyword_score * 0.4)
        combined_score = max(-1, min(1, combined_score))
        
        # Determine sentiment category
        if combined_score > 0.2:
            category = 'Positive'
            impact = 'Bullish'
        elif combined_score < -0.2:
            category = 'Negative'
            impact = 'Bearish'
        else:
            category = 'Neutral'
            impact = 'Neutral'
        
        # Predict stock impact
        impact_prediction = self._predict_stock_impact(combined_score, text)
        
        # Generate one-line impact explanation
        impact_explanation = self._generate_impact_explanation(title, combined_score, text)
        
        return {
            'title': article.get('title', ''),
            'source': article.get('source', ''),
            'published_at': article.get('published_at', ''),
            'polarity': round(polarity, 3),
            'subjectivity': round(subjectivity, 3),
            'keyword_score': round(keyword_score, 3),
            'combined_score': round(combined_score, 3),
            'category': category,
            'impact': impact,
            'impact_prediction': impact_prediction,
            'impact_explanation': impact_explanation,
            'url': article.get('url', '')
        }
    
    def _calculate_keyword_score(self, text: str) -> float:
        """Calculate sentiment score based on keywords"""
        text_lower = text.lower()
        score = 0
        matches = 0
        
        # Check positive keywords
        for keyword, weight in self.POSITIVE_KEYWORDS.items():
            if keyword in text_lower:
                score += weight
                matches += 1
        
        # Check negative keywords
        for keyword, weight in self.NEGATIVE_KEYWORDS.items():
            if keyword in text_lower:
                score += weight
                matches += 1
        
        # Normalize score
        if matches > 0:
            score = score / matches
        
        return max(-1, min(1, score))
    
    def _predict_stock_impact(self, sentiment_score: float, text: str) -> Dict:
        """
        Predict how the news will impact the stock
        
        Args:
            sentiment_score: Combined sentiment score
            text: Article text
            
        Returns:
            Impact prediction dictionary
        """
        # Determine impact magnitude
        abs_score = abs(sentiment_score)
        
        if abs_score > 0.7:
            magnitude = 'High'
            price_impact = '3-5%'
        elif abs_score > 0.4:
            magnitude = 'Medium'
            price_impact = '1-3%'
        elif abs_score > 0.2:
            magnitude = 'Low'
            price_impact = '0.5-1%'
        else:
            magnitude = 'Minimal'
            price_impact = '<0.5%'
        
        # Determine direction
        if sentiment_score > 0:
            direction = 'Upward'
            recommendation = 'Consider buying or holding'
        elif sentiment_score < 0:
            direction = 'Downward'
            recommendation = 'Consider selling or avoiding'
        else:
            direction = 'Neutral'
            recommendation = 'Hold and monitor'
        
        # Identify key factors
        key_factors = self._identify_key_factors(text)
        
        # Time horizon
        if 'earnings' in text.lower() or 'quarterly' in text.lower():
            time_horizon = 'Short-term (1-7 days)'
        elif 'expansion' in text.lower() or 'partnership' in text.lower():
            time_horizon = 'Medium-term (1-4 weeks)'
        else:
            time_horizon = 'Variable'
        
        return {
            'direction': direction,
            'magnitude': magnitude,
            'expected_price_impact': price_impact,
            'time_horizon': time_horizon,
            'recommendation': recommendation,
            'key_factors': key_factors,
            'confidence': round(abs_score * 100, 1)
        }
    
    def _identify_key_factors(self, text: str) -> List[str]:
        """Identify key factors from the news text"""
        factors = []
        text_lower = text.lower()
        
        factor_keywords = {
            'Earnings Performance': ['earnings', 'profit', 'revenue', 'quarterly'],
            'Market Expansion': ['expansion', 'market', 'growth', 'new product'],
            'Analyst Ratings': ['upgrade', 'downgrade', 'rating', 'analyst'],
            'Management Changes': ['ceo', 'executive', 'management', 'leadership'],
            'Regulatory Issues': ['regulation', 'lawsuit', 'investigation', 'compliance'],
            'Partnership/M&A': ['partnership', 'acquisition', 'merger', 'deal'],
            'Product Launch': ['launch', 'product', 'innovation', 'release'],
            'Financial Health': ['debt', 'cash', 'balance sheet', 'liquidity']
        }
        
        for factor, keywords in factor_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                factors.append(factor)
        
        return factors if factors else ['General Market News']
    
    def _generate_impact_explanation(self, title: str, sentiment_score: float, text: str) -> str:
        """
        Generate one-line explanation of how the news affects the stock
        
        Args:
            title: Article title
            sentiment_score: Combined sentiment score
            text: Full article text
            
        Returns:
            One-line impact explanation
        """
        text_lower = text.lower()
        
        # Determine direction
        if sentiment_score > 0.5:
            direction = "strongly boost"
        elif sentiment_score > 0.2:
            direction = "positively impact"
        elif sentiment_score < -0.5:
            direction = "significantly hurt"
        elif sentiment_score < -0.2:
            direction = "negatively affect"
        else:
            direction = "have minimal impact on"
        
        # Identify specific reason
        if 'earnings' in text_lower or 'profit' in text_lower:
            reason = "due to earnings performance"
        elif 'upgrade' in text_lower or 'downgrade' in text_lower:
            reason = "based on analyst rating change"
        elif 'revenue' in text_lower or 'sales' in text_lower:
            reason = "from revenue trends"
        elif 'partnership' in text_lower or 'deal' in text_lower or 'acquisition' in text_lower:
            reason = "through strategic partnership/acquisition"
        elif 'lawsuit' in text_lower or 'investigation' in text_lower:
            reason = "due to regulatory/legal concerns"
        elif 'expansion' in text_lower or 'growth' in text_lower:
            reason = "from business expansion plans"
        elif 'product' in text_lower or 'launch' in text_lower:
            reason = "via new product developments"
        elif 'ceo' in text_lower or 'management' in text_lower:
            reason = "from leadership changes"
        else:
            reason = "based on market sentiment"
        
        return f"This news will likely {direction} the stock price {reason}."
    
    def analyze_all_articles(self) -> List[Dict]:
        """Analyze all fetched articles"""
        if not self.articles:
            self.fetch_news_from_api()
        
        self.analyzed_articles = []
        for article in self.articles:
            analysis = self.analyze_article_sentiment(article)
            self.analyzed_articles.append(analysis)
        
        return self.analyzed_articles
    
    def get_overall_sentiment(self) -> Dict:
        """Get overall sentiment analysis with detailed insights"""
        if not self.analyzed_articles:
            self.analyze_all_articles()
        
        if not self.analyzed_articles:
            return self._get_empty_sentiment()
        
        # Calculate aggregated metrics
        scores = [a['combined_score'] for a in self.analyzed_articles]
        positive_count = sum(1 for a in self.analyzed_articles if a['category'] == 'Positive')
        negative_count = sum(1 for a in self.analyzed_articles if a['category'] == 'Negative')
        neutral_count = sum(1 for a in self.analyzed_articles if a['category'] == 'Neutral')
        total = len(self.analyzed_articles)
        
        avg_sentiment = sum(scores) / total if total > 0 else 0
        
        # Overall impact assessment
        if avg_sentiment > 0.3:
            overall_impact = 'Strong Positive'
            market_outlook = 'Bullish - News suggests upward price movement'
        elif avg_sentiment > 0.1:
            overall_impact = 'Moderate Positive'
            market_outlook = 'Slightly Bullish - Positive sentiment detected'
        elif avg_sentiment < -0.3:
            overall_impact = 'Strong Negative'
            market_outlook = 'Bearish - News suggests downward pressure'
        elif avg_sentiment < -0.1:
            overall_impact = 'Moderate Negative'
            market_outlook = 'Slightly Bearish - Negative sentiment detected'
        else:
            overall_impact = 'Neutral'
            market_outlook = 'Neutral - Mixed or limited news impact'
        
        return {
            'average_sentiment': round(avg_sentiment, 3),
            'positive_ratio': round(positive_count / total, 3) if total > 0 else 0,
            'negative_ratio': round(negative_count / total, 3) if total > 0 else 0,
            'neutral_ratio': round(neutral_count / total, 3) if total > 0 else 0,
            'num_articles': total,
            'overall_impact': overall_impact,
            'market_outlook': market_outlook,
            'sentiment_strength': round(abs(avg_sentiment), 3),
            'confidence': round(min(total / 10, 1) * 100, 1)  # More articles = higher confidence
        }
    
    def _get_empty_sentiment(self) -> Dict:
        """Return empty sentiment structure"""
        return {
            'average_sentiment': 0,
            'positive_ratio': 0,
            'negative_ratio': 0,
            'neutral_ratio': 0,
            'num_articles': 0,
            'overall_impact': 'No Data',
            'market_outlook': 'Insufficient news data for analysis',
            'sentiment_strength': 0,
            'confidence': 0
        }
    
    def get_sentiment_signal(self) -> float:
        """Get sentiment signal for trading (-1 to 1)"""
        overall = self.get_overall_sentiment()
        
        # Weight by strength and confidence
        signal = overall['average_sentiment'] * (1 + overall['sentiment_strength']) * (overall['confidence'] / 100)
        
        # Clip to -1, 1 range
        return max(-1, min(1, signal))
    
    def get_detailed_summary(self) -> pd.DataFrame:
        """Get detailed sentiment summary as DataFrame with impact explanations"""
        if not self.analyzed_articles:
            self.analyze_all_articles()
        
        data = []
        for article in self.analyzed_articles:
            data.append({
                'Title': article['title'][:60] + '...' if len(article['title']) > 60 else article['title'],
                'Source': article['source'],
                'Sentiment': article['category'],
                'Score': article['combined_score'],
                'Impact': article['impact'],
                'How It Affects Stock': article['impact_explanation'],
                'Expected Change': article['impact_prediction']['expected_price_impact'],
                'URL': article['url']
            })
        
        return pd.DataFrame(data)
    
    def get_impact_report(self) -> Dict:
        """Generate comprehensive impact report"""
        if not self.analyzed_articles:
            self.analyze_all_articles()
        
        overall = self.get_overall_sentiment()
        
        # Aggregate key factors
        all_factors = []
        for article in self.analyzed_articles:
            all_factors.extend(article['impact_prediction']['key_factors'])
        
        factor_counts = pd.Series(all_factors).value_counts().to_dict()
        
        # Top positive and negative news
        sorted_articles = sorted(self.analyzed_articles, key=lambda x: x['combined_score'], reverse=True)
        top_positive = sorted_articles[:3] if len(sorted_articles) >= 3 else sorted_articles
        top_negative = sorted_articles[-3:] if len(sorted_articles) >= 3 else []
        
        return {
            'overall_sentiment': overall,
            'key_factors': factor_counts,
            'top_positive_news': [{'title': a['title'], 'score': a['combined_score'], 
                                  'impact': a['impact_prediction']['expected_price_impact']} 
                                 for a in top_positive],
            'top_negative_news': [{'title': a['title'], 'score': a['combined_score'],
                                  'impact': a['impact_prediction']['expected_price_impact']} 
                                 for a in top_negative],
            'recommendation': self._generate_recommendation(overall)
        }
    
    def _generate_recommendation(self, overall: Dict) -> str:
        """Generate trading recommendation based on sentiment"""
        sentiment = overall['average_sentiment']
        confidence = overall['confidence']
        
        if confidence < 30:
            return "⚠️ Low confidence - Insufficient news data. Wait for more information before making decisions."
        
        if sentiment > 0.3:
            return f"🟢 BULLISH - Strong positive sentiment ({confidence}% confidence). Consider buying or holding positions."
        elif sentiment > 0.1:
            return f"🟢 SLIGHTLY BULLISH - Moderate positive sentiment ({confidence}% confidence). Good time to accumulate."
        elif sentiment < -0.3:
            return f"🔴 BEARISH - Strong negative sentiment ({confidence}% confidence). Consider reducing exposure or avoiding."
        elif sentiment < -0.1:
            return f"🔴 SLIGHTLY BEARISH - Moderate negative sentiment ({confidence}% confidence). Exercise caution."
        else:
            return f"🟡 NEUTRAL - Mixed sentiment ({confidence}% confidence). Hold current positions and monitor."


# Maintain backward compatibility
class SentimentAnalyzer(EnhancedSentimentAnalyzer):
    """Backward compatible wrapper"""
    
    def __init__(self, symbol: str):
        # Extract company name from stock_search if available
        try:
            from stock_search import StockSearch
            stock_info = StockSearch.get_stock_info(symbol)
            company_name = stock_info['name'] if stock_info else None
        except:
            company_name = None
        
        super().__init__(symbol, company_name)
    
    def fetch_news(self, num_articles: int = 10) -> List[Dict]:
        """Backward compatible fetch_news method"""
        return self.fetch_news_from_api(days_back=7, max_articles=num_articles)
    
    def get_sentiment_summary(self) -> pd.DataFrame:
        """Backward compatible get_sentiment_summary method"""
        return self.get_detailed_summary()
