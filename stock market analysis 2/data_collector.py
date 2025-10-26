"""
Data Collection and Processing Module
Handles fetching and preprocessing stock market data
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Optional, Tuple
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataCollector:
    """Collects and preprocesses stock market data"""
    
    def __init__(self, symbol: str, period: str = '2y'):
        """
        Initialize DataCollector
        
        Args:
            symbol: Stock ticker symbol
            period: Data period (e.g., '1y', '2y', '5y')
        """
        self.symbol = symbol.upper()
        self.period = period
        self.data = None
        self.stock_info = None
        
    def fetch_data(self) -> pd.DataFrame:
        """
        Fetch historical stock data
        
        Returns:
            DataFrame with OHLCV data
        """
        try:
            logger.info(f"Fetching data for {self.symbol}")
            ticker = yf.Ticker(self.symbol)
            self.data = ticker.history(period=self.period)
            self.stock_info = ticker.info
            
            if self.data.empty:
                raise ValueError(f"No data found for symbol {self.symbol}")
            
            logger.info(f"Successfully fetched {len(self.data)} data points")
            return self.data
            
        except Exception as e:
            logger.error(f"Error fetching data: {str(e)}")
            raise
    
    def preprocess_data(self) -> pd.DataFrame:
        """
        Preprocess data: handle missing values, outliers
        
        Returns:
            Preprocessed DataFrame
        """
        if self.data is None:
            self.fetch_data()
        
        df = self.data.copy()
        
        # Handle missing values - updated for pandas 2.x
        df = df.ffill().bfill()
        
        # Remove any remaining NaN values
        df = df.dropna()
        
        # Ensure proper data types
        numeric_columns = ['Open', 'High', 'Low', 'Close', 'Volume']
        for col in numeric_columns:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        # Remove outliers using IQR method
        df = self._remove_outliers(df)
        
        logger.info(f"Data preprocessed: {len(df)} rows")
        return df
    
    def _remove_outliers(self, df: pd.DataFrame, threshold: float = 3.0) -> pd.DataFrame:
        """
        Remove outliers using modified Z-score method
        
        Args:
            df: Input DataFrame
            threshold: Z-score threshold
            
        Returns:
            DataFrame with outliers removed
        """
        # Get numeric columns - use 'number' as string for pandas 2.x compatibility
        numeric_cols = df.select_dtypes(include=['number']).columns
        
        for col in numeric_cols:
            if col != 'Volume':  # Keep volume as is
                median = df[col].median()
                mad = np.median(np.abs(df[col] - median))
                if mad != 0:
                    modified_z_scores = 0.6745 * (df[col] - median) / mad
                    # Use boolean indexing properly
                    mask = np.abs(modified_z_scores) < threshold
                    df = df[mask]
        
        return df
    
    def get_stock_info(self) -> dict:
        """
        Get stock information
        
        Returns:
            Dictionary with stock info
        """
        if self.stock_info is None:
            ticker = yf.Ticker(self.symbol)
            self.stock_info = ticker.info
        
        return {
            'symbol': self.symbol,
            'name': self.stock_info.get('longName', self.symbol),
            'sector': self.stock_info.get('sector', 'N/A'),
            'industry': self.stock_info.get('industry', 'N/A'),
            'market_cap': self.stock_info.get('marketCap', 0),
            'pe_ratio': self.stock_info.get('trailingPE', 0),
            'dividend_yield': self.stock_info.get('dividendYield', 0),
            '52w_high': self.stock_info.get('fiftyTwoWeekHigh', 0),
            '52w_low': self.stock_info.get('fiftyTwoWeekLow', 0)
        }
    
    def calculate_historical_returns(self, investment_amount: float, years_back: int) -> dict:
        """
        Calculate returns if invested X amount Y years ago
        
        Args:
            investment_amount: Amount to invest
            years_back: Number of years to look back
            
        Returns:
            Dictionary with return calculations
        """
        try:
            # Fetch historical data for the period
            import yfinance as yf
            from datetime import datetime, timedelta
            
            end_date = datetime.now()
            start_date = end_date - timedelta(days=years_back * 365)
            
            hist_data = yf.download(self.symbol, start=start_date, end=end_date, progress=False)
            
            if hist_data.empty or len(hist_data) < 2:
                return None
            
            # Get first and last prices
            initial_price = hist_data['Close'].iloc[0]
            final_price = hist_data['Close'].iloc[-1]
            
            # Calculate shares bought
            shares_bought = investment_amount / initial_price
            
            # Calculate final value
            final_value = shares_bought * final_price
            
            # Calculate returns
            total_return = final_value - investment_amount
            total_return_pct = (total_return / investment_amount) * 100
            
            # Calculate annualized return
            actual_years = (hist_data.index[-1] - hist_data.index[0]).days / 365.25
            annualized_return = (((final_value / investment_amount) ** (1 / actual_years)) - 1) * 100
            
            # Calculate CAGR
            cagr = annualized_return
            
            # Get high and low during period
            highest_price = hist_data['Close'].max()
            lowest_price = hist_data['Close'].min()
            max_value = shares_bought * highest_price
            min_value = shares_bought * lowest_price
            
            return {
                'investment_amount': investment_amount,
                'years_back': years_back,
                'actual_years': round(actual_years, 2),
                'initial_price': round(initial_price, 2),
                'final_price': round(final_price, 2),
                'shares_bought': round(shares_bought, 4),
                'final_value': round(final_value, 2),
                'total_return': round(total_return, 2),
                'total_return_pct': round(total_return_pct, 2),
                'annualized_return': round(annualized_return, 2),
                'cagr': round(cagr, 2),
                'highest_price': round(highest_price, 2),
                'lowest_price': round(lowest_price, 2),
                'max_value': round(max_value, 2),
                'min_value': round(min_value, 2),
                'max_gain': round(max_value - investment_amount, 2),
                'max_loss': round(min_value - investment_amount, 2),
                'start_date': hist_data.index[0].strftime('%Y-%m-%d'),
                'end_date': hist_data.index[-1].strftime('%Y-%m-%d')
            }
            
        except Exception as e:
            logger.error(f"Error calculating historical returns: {str(e)}")
            return None
    
    def prepare_features(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
        """
        Prepare features and target for modeling
        
        Args:
            df: Input DataFrame with technical indicators
            
        Returns:
            Tuple of (features DataFrame, target Series)
        """
        # Create target variable (next day's close price)
        df['Target'] = df['Close'].shift(-1)
        
        # Remove last row (no target)
        df = df[:-1]
        
        # Select feature columns (exclude target and date)
        feature_cols = [col for col in df.columns if col not in ['Target', 'Dividends', 'Stock Splits']]
        
        X = df[feature_cols]
        y = df['Target']
        
        # Remove any remaining NaN values
        # Drop rows where any feature or target is NaN
        mask = ~(X.isna().any(axis=1) | y.isna())
        X = X[mask]
        y = y[mask]
        
        # Final check - fill any remaining NaN with forward fill then backward fill
        X = X.ffill().bfill()
        
        # If still any NaN, fill with 0 (last resort)
        X = X.fillna(0)
        
        logger.info(f"Features prepared: {len(X)} samples, {len(X.columns)} features")
        
        return X, y
    
    def split_data(self, X: pd.DataFrame, y: pd.Series, 
                   train_size: float = 0.8) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
        """
        Split data into train and test sets (time series split)
        
        Args:
            X: Features
            y: Target
            train_size: Proportion of data for training
            
        Returns:
            X_train, X_test, y_train, y_test
        """
        split_idx = int(len(X) * train_size)
        
        X_train = X.iloc[:split_idx]
        X_test = X.iloc[split_idx:]
        y_train = y.iloc[:split_idx]
        y_test = y.iloc[split_idx:]
        
        logger.info(f"Data split: Train={len(X_train)}, Test={len(X_test)}")
        
        return X_train, X_test, y_train, y_test
