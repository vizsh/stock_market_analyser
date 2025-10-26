"""
Stock Search Module
Provides stock search and autocomplete functionality
"""

import pandas as pd
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)


class StockSearch:
    """Search and autocomplete for stock symbols"""
    
    # Popular stocks database with Indian stocks
    STOCK_DATABASE = {
        # US Stocks - Technology
        'AAPL': {'name': 'Apple Inc.', 'exchange': 'NASDAQ', 'country': 'US'},
        'MSFT': {'name': 'Microsoft Corporation', 'exchange': 'NASDAQ', 'country': 'US'},
        'GOOGL': {'name': 'Alphabet Inc. (Google)', 'exchange': 'NASDAQ', 'country': 'US'},
        'AMZN': {'name': 'Amazon.com Inc.', 'exchange': 'NASDAQ', 'country': 'US'},
        'META': {'name': 'Meta Platforms Inc. (Facebook)', 'exchange': 'NASDAQ', 'country': 'US'},
        'TSLA': {'name': 'Tesla Inc.', 'exchange': 'NASDAQ', 'country': 'US'},
        'NVDA': {'name': 'NVIDIA Corporation', 'exchange': 'NASDAQ', 'country': 'US'},
        'AMD': {'name': 'Advanced Micro Devices', 'exchange': 'NASDAQ', 'country': 'US'},
        'INTC': {'name': 'Intel Corporation', 'exchange': 'NASDAQ', 'country': 'US'},
        'ORCL': {'name': 'Oracle Corporation', 'exchange': 'NYSE', 'country': 'US'},
        'IBM': {'name': 'IBM Corporation', 'exchange': 'NYSE', 'country': 'US'},
        'CRM': {'name': 'Salesforce Inc.', 'exchange': 'NYSE', 'country': 'US'},
        'ADBE': {'name': 'Adobe Inc.', 'exchange': 'NASDAQ', 'country': 'US'},
        'NFLX': {'name': 'Netflix Inc.', 'exchange': 'NASDAQ', 'country': 'US'},
        
        # US Stocks - Finance
        'JPM': {'name': 'JPMorgan Chase & Co.', 'exchange': 'NYSE', 'country': 'US'},
        'BAC': {'name': 'Bank of America Corp.', 'exchange': 'NYSE', 'country': 'US'},
        'WFC': {'name': 'Wells Fargo & Co.', 'exchange': 'NYSE', 'country': 'US'},
        'GS': {'name': 'Goldman Sachs Group', 'exchange': 'NYSE', 'country': 'US'},
        'MS': {'name': 'Morgan Stanley', 'exchange': 'NYSE', 'country': 'US'},
        'V': {'name': 'Visa Inc.', 'exchange': 'NYSE', 'country': 'US'},
        'MA': {'name': 'Mastercard Inc.', 'exchange': 'NYSE', 'country': 'US'},
        'AXP': {'name': 'American Express Co.', 'exchange': 'NYSE', 'country': 'US'},
        
        # US Stocks - Consumer
        'WMT': {'name': 'Walmart Inc.', 'exchange': 'NYSE', 'country': 'US'},
        'HD': {'name': 'Home Depot Inc.', 'exchange': 'NYSE', 'country': 'US'},
        'DIS': {'name': 'Walt Disney Co.', 'exchange': 'NYSE', 'country': 'US'},
        'NKE': {'name': 'Nike Inc.', 'exchange': 'NYSE', 'country': 'US'},
        'MCD': {'name': 'McDonald\'s Corp.', 'exchange': 'NYSE', 'country': 'US'},
        'SBUX': {'name': 'Starbucks Corporation', 'exchange': 'NASDAQ', 'country': 'US'},
        'KO': {'name': 'Coca-Cola Company', 'exchange': 'NYSE', 'country': 'US'},
        'PEP': {'name': 'PepsiCo Inc.', 'exchange': 'NASDAQ', 'country': 'US'},
        
        # US Stocks - Healthcare
        'JNJ': {'name': 'Johnson & Johnson', 'exchange': 'NYSE', 'country': 'US'},
        'UNH': {'name': 'UnitedHealth Group', 'exchange': 'NYSE', 'country': 'US'},
        'PFE': {'name': 'Pfizer Inc.', 'exchange': 'NYSE', 'country': 'US'},
        'ABBV': {'name': 'AbbVie Inc.', 'exchange': 'NYSE', 'country': 'US'},
        'TMO': {'name': 'Thermo Fisher Scientific', 'exchange': 'NYSE', 'country': 'US'},
        'ABT': {'name': 'Abbott Laboratories', 'exchange': 'NYSE', 'country': 'US'},
        
        # Indian Stocks - Technology (NSE)
        'TCS.NS': {'name': 'Tata Consultancy Services', 'exchange': 'NSE', 'country': 'India'},
        'INFY.NS': {'name': 'Infosys Limited', 'exchange': 'NSE', 'country': 'India'},
        'WIPRO.NS': {'name': 'Wipro Limited', 'exchange': 'NSE', 'country': 'India'},
        'HCLTECH.NS': {'name': 'HCL Technologies', 'exchange': 'NSE', 'country': 'India'},
        'TECHM.NS': {'name': 'Tech Mahindra', 'exchange': 'NSE', 'country': 'India'},
        'LTI.NS': {'name': 'LTI Mindtree', 'exchange': 'NSE', 'country': 'India'},
        
        # Indian Stocks - Finance (NSE)
        'HDFCBANK.NS': {'name': 'HDFC Bank', 'exchange': 'NSE', 'country': 'India'},
        'ICICIBANK.NS': {'name': 'ICICI Bank', 'exchange': 'NSE', 'country': 'India'},
        'SBIN.NS': {'name': 'State Bank of India', 'exchange': 'NSE', 'country': 'India'},
        'AXISBANK.NS': {'name': 'Axis Bank', 'exchange': 'NSE', 'country': 'India'},
        'KOTAKBANK.NS': {'name': 'Kotak Mahindra Bank', 'exchange': 'NSE', 'country': 'India'},
        'BAJFINANCE.NS': {'name': 'Bajaj Finance', 'exchange': 'NSE', 'country': 'India'},
        'HDFCLIFE.NS': {'name': 'HDFC Life Insurance', 'exchange': 'NSE', 'country': 'India'},
        'SBILIFE.NS': {'name': 'SBI Life Insurance', 'exchange': 'NSE', 'country': 'India'},
        
        # Indian Stocks - Consumer (NSE)
        'RELIANCE.NS': {'name': 'Reliance Industries', 'exchange': 'NSE', 'country': 'India'},
        'ITC.NS': {'name': 'ITC Limited', 'exchange': 'NSE', 'country': 'India'},
        'HINDUNILVR.NS': {'name': 'Hindustan Unilever', 'exchange': 'NSE', 'country': 'India'},
        'ASIANPAINT.NS': {'name': 'Asian Paints', 'exchange': 'NSE', 'country': 'India'},
        'MARUTI.NS': {'name': 'Maruti Suzuki India', 'exchange': 'NSE', 'country': 'India'},
        'TATAMOTORS.NS': {'name': 'Tata Motors', 'exchange': 'NSE', 'country': 'India'},
        'TITAN.NS': {'name': 'Titan Company', 'exchange': 'NSE', 'country': 'India'},
        'NESTLEIND.NS': {'name': 'Nestle India', 'exchange': 'NSE', 'country': 'India'},
        
        # Indian Stocks - Pharma (NSE)
        'SUNPHARMA.NS': {'name': 'Sun Pharmaceutical', 'exchange': 'NSE', 'country': 'India'},
        'DRREDDY.NS': {'name': 'Dr. Reddy\'s Laboratories', 'exchange': 'NSE', 'country': 'India'},
        'CIPLA.NS': {'name': 'Cipla Limited', 'exchange': 'NSE', 'country': 'India'},
        'DIVISLAB.NS': {'name': 'Divi\'s Laboratories', 'exchange': 'NSE', 'country': 'India'},
        'BIOCON.NS': {'name': 'Biocon Limited', 'exchange': 'NSE', 'country': 'India'},
        
        # Indian Stocks - Conglomerate (NSE)
        'TATASTEEL.NS': {'name': 'Tata Steel', 'exchange': 'NSE', 'country': 'India'},
        'TATAPOWER.NS': {'name': 'Tata Power', 'exchange': 'NSE', 'country': 'India'},
        'LT.NS': {'name': 'Larsen & Toubro', 'exchange': 'NSE', 'country': 'India'},
        'ADANIENT.NS': {'name': 'Adani Enterprises', 'exchange': 'NSE', 'country': 'India'},
        'ADANIPORTS.NS': {'name': 'Adani Ports', 'exchange': 'NSE', 'country': 'India'},
        'ULTRACEMCO.NS': {'name': 'UltraTech Cement', 'exchange': 'NSE', 'country': 'India'},
        'BHARTIARTL.NS': {'name': 'Bharti Airtel', 'exchange': 'NSE', 'country': 'India'},
        'POWERGRID.NS': {'name': 'Power Grid Corporation', 'exchange': 'NSE', 'country': 'India'},
        
        # Indian Stocks - BSE (Bombay Stock Exchange)
        'TCS.BO': {'name': 'Tata Consultancy Services', 'exchange': 'BSE', 'country': 'India'},
        'INFY.BO': {'name': 'Infosys Limited', 'exchange': 'BSE', 'country': 'India'},
        'RELIANCE.BO': {'name': 'Reliance Industries', 'exchange': 'BSE', 'country': 'India'},
        'HDFCBANK.BO': {'name': 'HDFC Bank', 'exchange': 'BSE', 'country': 'India'},
        'ICICIBANK.BO': {'name': 'ICICI Bank', 'exchange': 'BSE', 'country': 'India'},
    }
    
    @classmethod
    def search(cls, query: str, limit: int = 10) -> List[Dict]:
        """
        Search for stocks matching the query
        
        Args:
            query: Search query (symbol or name)
            limit: Maximum number of results
            
        Returns:
            List of matching stocks
        """
        if not query:
            return []
        
        query = query.upper().strip()
        results = []
        
        for symbol, info in cls.STOCK_DATABASE.items():
            # Match by symbol
            if query in symbol.upper():
                results.append({
                    'symbol': symbol,
                    'name': info['name'],
                    'exchange': info['exchange'],
                    'country': info['country'],
                    'display': f"{symbol} - {info['name']} ({info['exchange']}, {info['country']})"
                })
            # Match by name
            elif query in info['name'].upper():
                results.append({
                    'symbol': symbol,
                    'name': info['name'],
                    'exchange': info['exchange'],
                    'country': info['country'],
                    'display': f"{symbol} - {info['name']} ({info['exchange']}, {info['country']})"
                })
        
        # Sort by relevance (exact symbol match first)
        results.sort(key=lambda x: (
            0 if x['symbol'].startswith(query) else 1,
            x['symbol']
        ))
        
        return results[:limit]
    
    @classmethod
    def get_popular_stocks(cls, country: str = None) -> List[Dict]:
        """
        Get list of popular stocks
        
        Args:
            country: Filter by country ('US', 'India', or None for all)
            
        Returns:
            List of popular stocks
        """
        stocks = []
        
        for symbol, info in cls.STOCK_DATABASE.items():
            if country is None or info['country'] == country:
                stocks.append({
                    'symbol': symbol,
                    'name': info['name'],
                    'exchange': info['exchange'],
                    'country': info['country'],
                    'display': f"{symbol} - {info['name']}"
                })
        
        return stocks
    
    @classmethod
    def get_stock_info(cls, symbol: str) -> Dict:
        """
        Get information about a specific stock
        
        Args:
            symbol: Stock symbol
            
        Returns:
            Stock information dictionary
        """
        symbol = symbol.upper()
        if symbol in cls.STOCK_DATABASE:
            info = cls.STOCK_DATABASE[symbol]
            return {
                'symbol': symbol,
                'name': info['name'],
                'exchange': info['exchange'],
                'country': info['country']
            }
        return None
    
    @classmethod
    def get_indian_stocks(cls) -> List[Dict]:
        """Get all Indian stocks"""
        return cls.get_popular_stocks(country='India')
    
    @classmethod
    def get_us_stocks(cls) -> List[Dict]:
        """Get all US stocks"""
        return cls.get_popular_stocks(country='US')
