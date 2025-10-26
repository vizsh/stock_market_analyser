"""
Trading Signals Generator
Combines technical, sentiment, and prediction signals
"""

import numpy as np
import pandas as pd
from typing import Dict, Tuple
import logging

logger = logging.getLogger(__name__)


class TradingSignals:
    """Generate trading signals from multiple sources"""
    
    def __init__(self, weights: Dict[str, float] = None):
        """
        Initialize trading signals generator
        
        Args:
            weights: Dictionary with weights for different signal types
        """
        self.weights = weights or {
            'technical': 0.40,
            'sentiment': 0.40,
            'prediction': 0.20
        }
        
        # Normalize weights
        total = sum(self.weights.values())
        self.weights = {k: v/total for k, v in self.weights.items()}
    
    def generate_signal(self, 
                       technical_signals: Dict[str, float],
                       sentiment_signal: float,
                       prediction_signal: float,
                       current_price: float,
                       predicted_price: float) -> Dict:
        """
        Generate combined trading signal
        
        Args:
            technical_signals: Dictionary of technical indicator signals
            sentiment_signal: Sentiment analysis signal (-1 to 1)
            prediction_signal: Model prediction signal (-1 to 1)
            current_price: Current stock price
            predicted_price: Predicted stock price
            
        Returns:
            Dictionary with signal information
        """
        # Calculate component signals
        tech_signal = technical_signals.get('overall', 0)
        
        # Combine signals with weights
        combined_signal = (
            self.weights['technical'] * tech_signal +
            self.weights['sentiment'] * sentiment_signal +
            self.weights['prediction'] * prediction_signal
        )
        
        # Generate recommendation
        recommendation = self._get_recommendation(combined_signal)
        
        # Calculate confidence
        confidence = self._calculate_confidence(
            tech_signal, sentiment_signal, prediction_signal
        )
        
        # Calculate risk metrics
        risk_metrics = self._calculate_risk_metrics(
            current_price, predicted_price, technical_signals
        )
        
        # Generate explanation
        explanation = self._generate_explanation(
            recommendation, tech_signal, sentiment_signal, 
            prediction_signal, technical_signals
        )
        
        return {
            'signal': combined_signal,
            'recommendation': recommendation,
            'confidence': confidence,
            'technical_signal': tech_signal,
            'sentiment_signal': sentiment_signal,
            'prediction_signal': prediction_signal,
            'risk_metrics': risk_metrics,
            'explanation': explanation,
            'components': {
                'technical': {
                    'signal': tech_signal,
                    'weight': self.weights['technical'],
                    'contribution': tech_signal * self.weights['technical']
                },
                'sentiment': {
                    'signal': sentiment_signal,
                    'weight': self.weights['sentiment'],
                    'contribution': sentiment_signal * self.weights['sentiment']
                },
                'prediction': {
                    'signal': prediction_signal,
                    'weight': self.weights['prediction'],
                    'contribution': prediction_signal * self.weights['prediction']
                }
            }
        }
    
    def _get_recommendation(self, signal: float) -> str:
        """
        Get trading recommendation based on signal
        
        Args:
            signal: Combined signal value
            
        Returns:
            Recommendation string
        """
        if signal > 0.3:
            return "STRONG BUY"
        elif signal > 0.1:
            return "BUY"
        elif signal > -0.1:
            return "HOLD"
        elif signal > -0.3:
            return "SELL"
        else:
            return "STRONG SELL"
    
    def _calculate_confidence(self, tech_signal: float, 
                             sentiment_signal: float,
                             prediction_signal: float) -> float:
        """
        Calculate confidence based on signal agreement
        
        Args:
            tech_signal: Technical signal
            sentiment_signal: Sentiment signal
            prediction_signal: Prediction signal
            
        Returns:
            Confidence score (0-1)
        """
        signals = [tech_signal, sentiment_signal, prediction_signal]
        
        # Calculate standard deviation of signals
        std = np.std(signals)
        
        # Lower std = higher agreement = higher confidence
        # Map std (0 to ~2) to confidence (1 to 0)
        confidence = 1 / (1 + std)
        
        return confidence
    
    def _calculate_risk_metrics(self, current_price: float,
                                predicted_price: float,
                                technical_signals: Dict[str, float]) -> Dict:
        """
        Calculate risk metrics
        
        Args:
            current_price: Current stock price
            predicted_price: Predicted price
            technical_signals: Technical indicator signals
            
        Returns:
            Dictionary with risk metrics
        """
        # Expected return
        expected_return = ((predicted_price - current_price) / current_price) * 100
        
        # Stop loss (5% below current price)
        stop_loss = current_price * 0.95
        
        # Take profit (10% above current price or predicted price, whichever is higher)
        take_profit = max(current_price * 1.10, predicted_price)
        
        # Risk/Reward ratio
        risk = current_price - stop_loss
        reward = take_profit - current_price
        risk_reward_ratio = reward / risk if risk > 0 else 0
        
        # Volatility indicator (from technical signals if available)
        volatility = "Medium"  # Default
        
        return {
            'expected_return_pct': round(expected_return, 2),
            'stop_loss': round(stop_loss, 2),
            'take_profit': round(take_profit, 2),
            'risk_reward_ratio': round(risk_reward_ratio, 2),
            'volatility': volatility
        }
    
    def _generate_explanation(self, recommendation: str,
                             tech_signal: float,
                             sentiment_signal: float,
                             prediction_signal: float,
                             technical_signals: Dict[str, float]) -> str:
        """
        Generate human-readable explanation
        
        Args:
            recommendation: Trading recommendation
            tech_signal: Technical signal
            sentiment_signal: Sentiment signal
            prediction_signal: Prediction signal
            technical_signals: Detailed technical signals
            
        Returns:
            Explanation string
        """
        explanations = []
        
        # Overall recommendation
        explanations.append(f"**Recommendation: {recommendation}**\n")
        
        # Technical analysis
        tech_desc = self._describe_signal(tech_signal, "Technical indicators")
        explanations.append(f"📊 {tech_desc}")
        
        # Add specific technical indicator insights
        if 'rsi' in technical_signals:
            rsi_val = technical_signals['rsi']
            if rsi_val > 0.5:
                explanations.append("  - RSI indicates oversold conditions (potential buy)")
            elif rsi_val < -0.5:
                explanations.append("  - RSI indicates overbought conditions (potential sell)")
        
        if 'macd' in technical_signals:
            macd_val = technical_signals['macd']
            if macd_val > 0:
                explanations.append("  - MACD shows bullish momentum")
            else:
                explanations.append("  - MACD shows bearish momentum")
        
        if 'ma' in technical_signals:
            ma_val = technical_signals['ma']
            if ma_val > 0:
                explanations.append("  - Price is above key moving averages (bullish)")
            elif ma_val < 0:
                explanations.append("  - Price is below key moving averages (bearish)")
        
        # Sentiment analysis
        sent_desc = self._describe_signal(sentiment_signal, "Market sentiment")
        explanations.append(f"\n💭 {sent_desc}")
        
        # Prediction
        pred_desc = self._describe_signal(prediction_signal, "ML model predictions")
        explanations.append(f"\n🤖 {pred_desc}")
        
        return "\n".join(explanations)
    
    def _describe_signal(self, signal: float, source: str) -> str:
        """
        Describe a signal in human-readable form
        
        Args:
            signal: Signal value (-1 to 1)
            source: Source of the signal
            
        Returns:
            Description string
        """
        if signal > 0.5:
            return f"{source} are strongly bullish"
        elif signal > 0.2:
            return f"{source} are moderately bullish"
        elif signal > -0.2:
            return f"{source} are neutral"
        elif signal > -0.5:
            return f"{source} are moderately bearish"
        else:
            return f"{source} are strongly bearish"
    
    def calculate_position_size(self, 
                               portfolio_value: float,
                               risk_per_trade: float,
                               current_price: float,
                               stop_loss: float) -> Dict:
        """
        Calculate recommended position size
        
        Args:
            portfolio_value: Total portfolio value
            risk_per_trade: Risk percentage per trade (e.g., 0.02 for 2%)
            current_price: Current stock price
            stop_loss: Stop loss price
            
        Returns:
            Dictionary with position sizing information
        """
        # Amount to risk
        risk_amount = portfolio_value * risk_per_trade
        
        # Risk per share
        risk_per_share = current_price - stop_loss
        
        # Number of shares
        if risk_per_share > 0:
            num_shares = int(risk_amount / risk_per_share)
        else:
            num_shares = 0
        
        # Position value
        position_value = num_shares * current_price
        
        # Position as percentage of portfolio
        position_pct = (position_value / portfolio_value) * 100 if portfolio_value > 0 else 0
        
        return {
            'num_shares': num_shares,
            'position_value': round(position_value, 2),
            'position_pct': round(position_pct, 2),
            'risk_amount': round(risk_amount, 2)
        }
