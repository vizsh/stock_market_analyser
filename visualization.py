"""
Visualization Module
Creates interactive charts for stock analysis
"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)


class Visualizer:
    """Create interactive visualizations for stock analysis"""
    
    @staticmethod
    def create_candlestick_chart(df: pd.DataFrame, 
                                 predictions: Dict = None,
                                 show_indicators: Dict[str, bool] = None) -> go.Figure:
        """
        Create interactive candlestick chart with technical indicators
        
        Args:
            df: DataFrame with OHLCV and technical indicators
            predictions: Dictionary with prediction data
            show_indicators: Dictionary indicating which indicators to show
            
        Returns:
            Plotly figure
        """
        if show_indicators is None:
            show_indicators = {
                'sma': True,
                'bollinger': True,
                'volume': True,
                'rsi': True,
                'macd': True
            }
        
        # Create subplots
        rows = 1 + show_indicators.get('volume', False) + \
               show_indicators.get('rsi', False) + show_indicators.get('macd', False)
        
        row_heights = [0.5]
        if show_indicators.get('volume', False):
            row_heights.append(0.15)
        if show_indicators.get('rsi', False):
            row_heights.append(0.15)
        if show_indicators.get('macd', False):
            row_heights.append(0.2)
        
        fig = make_subplots(
            rows=rows, cols=1,
            shared_xaxes=True,
            vertical_spacing=0.05,
            row_heights=row_heights,
            subplot_titles=['Price Chart', 'Volume', 'RSI', 'MACD'][:rows]
        )
        
        # Candlestick chart
        fig.add_trace(
            go.Candlestick(
                x=df.index,
                open=df['Open'],
                high=df['High'],
                low=df['Low'],
                close=df['Close'],
                name='Price',
                increasing_line_color='green',
                decreasing_line_color='red'
            ),
            row=1, col=1
        )
        
        # Moving Averages
        if show_indicators.get('sma', False):
            if 'SMA_20' in df.columns:
                fig.add_trace(
                    go.Scatter(x=df.index, y=df['SMA_20'], 
                              name='SMA 20', line=dict(color='blue', width=1)),
                    row=1, col=1
                )
            if 'SMA_50' in df.columns:
                fig.add_trace(
                    go.Scatter(x=df.index, y=df['SMA_50'], 
                              name='SMA 50', line=dict(color='orange', width=1)),
                    row=1, col=1
                )
            if 'SMA_200' in df.columns:
                fig.add_trace(
                    go.Scatter(x=df.index, y=df['SMA_200'], 
                              name='SMA 200', line=dict(color='purple', width=1)),
                    row=1, col=1
                )
        
        # Bollinger Bands
        if show_indicators.get('bollinger', False) and 'BB_Upper' in df.columns:
            fig.add_trace(
                go.Scatter(x=df.index, y=df['BB_Upper'], 
                          name='BB Upper', line=dict(color='gray', width=1, dash='dash')),
                row=1, col=1
            )
            fig.add_trace(
                go.Scatter(x=df.index, y=df['BB_Lower'], 
                          name='BB Lower', line=dict(color='gray', width=1, dash='dash'),
                          fill='tonexty', fillcolor='rgba(128,128,128,0.1)'),
                row=1, col=1
            )
        
        # Predictions
        if predictions:
            pred_dates = predictions.get('dates', [])
            pred_values = predictions.get('values', [])
            if pred_dates and pred_values:
                fig.add_trace(
                    go.Scatter(x=pred_dates, y=pred_values,
                              name='Prediction', mode='lines+markers',
                              line=dict(color='red', width=2, dash='dot')),
                    row=1, col=1
                )
        
        # Volume
        current_row = 2
        if show_indicators.get('volume', False):
            colors = ['red' if df['Close'].iloc[i] < df['Open'].iloc[i] else 'green' 
                     for i in range(len(df))]
            fig.add_trace(
                go.Bar(x=df.index, y=df['Volume'], name='Volume',
                      marker_color=colors, showlegend=False),
                row=current_row, col=1
            )
            current_row += 1
        
        # RSI
        if show_indicators.get('rsi', False) and 'RSI' in df.columns:
            fig.add_trace(
                go.Scatter(x=df.index, y=df['RSI'], name='RSI',
                          line=dict(color='purple', width=1)),
                row=current_row, col=1
            )
            # Add overbought/oversold lines
            fig.add_hline(y=70, line_dash="dash", line_color="red", 
                         row=current_row, col=1, opacity=0.5)
            fig.add_hline(y=30, line_dash="dash", line_color="green", 
                         row=current_row, col=1, opacity=0.5)
            current_row += 1
        
        # MACD
        if show_indicators.get('macd', False) and 'MACD' in df.columns:
            fig.add_trace(
                go.Scatter(x=df.index, y=df['MACD'], name='MACD',
                          line=dict(color='blue', width=1)),
                row=current_row, col=1
            )
            fig.add_trace(
                go.Scatter(x=df.index, y=df['MACD_Signal'], name='Signal',
                          line=dict(color='red', width=1)),
                row=current_row, col=1
            )
            if 'MACD_Histogram' in df.columns:
                colors = ['green' if val >= 0 else 'red' for val in df['MACD_Histogram']]
                fig.add_trace(
                    go.Bar(x=df.index, y=df['MACD_Histogram'], name='Histogram',
                          marker_color=colors, showlegend=False),
                    row=current_row, col=1
                )
        
        # Update layout
        fig.update_layout(
            title='Stock Price Analysis',
            xaxis_rangeslider_visible=False,
            height=800,
            hovermode='x unified',
            template='plotly_white'
        )
        
        fig.update_xaxes(title_text="Date", row=rows, col=1)
        
        return fig
    
    @staticmethod
    def create_prediction_chart(historical_data: pd.DataFrame,
                               predictions: Dict[str, np.ndarray],
                               actual_prices: pd.Series = None) -> go.Figure:
        """
        Create chart comparing model predictions
        
        Args:
            historical_data: Historical price data
            predictions: Dictionary of predictions from each model
            actual_prices: Actual prices for comparison
            
        Returns:
            Plotly figure
        """
        fig = go.Figure()
        
        # Historical prices
        fig.add_trace(
            go.Scatter(x=historical_data.index, y=historical_data['Close'],
                      name='Historical', mode='lines',
                      line=dict(color='black', width=2))
        )
        
        # Model predictions
        colors = {
            'random_forest': 'blue',
            'gradient_boosting': 'green',
            'svr': 'orange',
            'lstm': 'red',
            'ensemble': 'purple'
        }
        
        for model_name, pred_values in predictions.items():
            if len(pred_values) > 0:
                fig.add_trace(
                    go.Scatter(x=historical_data.index[-len(pred_values):],
                              y=pred_values,
                              name=model_name.replace('_', ' ').title(),
                              mode='lines',
                              line=dict(color=colors.get(model_name, 'gray'), 
                                      width=1, dash='dash'))
                )
        
        # Actual prices (if available)
        if actual_prices is not None:
            fig.add_trace(
                go.Scatter(x=actual_prices.index, y=actual_prices,
                          name='Actual', mode='markers',
                          marker=dict(color='red', size=8, symbol='x'))
            )
        
        fig.update_layout(
            title='Model Predictions Comparison',
            xaxis_title='Date',
            yaxis_title='Price',
            hovermode='x unified',
            template='plotly_white',
            height=500
        )
        
        return fig
    
    @staticmethod
    def create_future_prediction_chart(historical_data: pd.DataFrame,
                                       current_price: float,
                                       ensemble_prediction: float,
                                       predictions: Dict[str, np.ndarray],
                                       days_ahead: int = 5) -> go.Figure:
        """
        Create clean, modern visual prediction chart
        
        Args:
            historical_data: Historical price data
            current_price: Current stock price
            ensemble_prediction: Ensemble model prediction
            predictions: Individual model predictions
            days_ahead: Number of days to predict
            
        Returns:
            Plotly figure with future predictions
        """
        from datetime import timedelta
        
        fig = go.Figure()
        
        # Show last 30 days of historical data
        hist_data = historical_data.tail(30)
        
        # Historical prices - cleaner line with better contrast
        fig.add_trace(
            go.Scatter(
                x=hist_data.index,
                y=hist_data['Close'],
                name='Historical',
                mode='lines',
                line=dict(color='#2563EB', width=3),  # Better blue
                hovertemplate='<b>Historical</b><br>Date: %{x}<br>Price: $%{y:.2f}<extra></extra>'
            )
        )
        
        # Create future dates
        last_date = hist_data.index[-1]
        future_dates = [last_date + timedelta(days=i+1) for i in range(days_ahead)]
        
        # Ensemble prediction line - bold and clear
        prediction_line_x = [last_date] + future_dates
        prediction_line_y = [current_price] + [ensemble_prediction] * days_ahead
        
        fig.add_trace(
            go.Scatter(
                x=prediction_line_x,
                y=prediction_line_y,
                name='AI Prediction',
                mode='lines+markers',
                line=dict(color='#059669', width=4, dash='dot'),  # Better green
                marker=dict(size=8, color='#059669', symbol='diamond'),
                hovertemplate='<b>Prediction</b><br>Date: %{x}<br>Price: $%{y:.2f}<extra></extra>'
            )
        )
        
        # Add prediction range (confidence interval) - subtle
        if predictions:
            pred_values = [p[-1] if len(p) > 0 else ensemble_prediction for p in predictions.values()]
            std_dev = np.std(pred_values)
            
            upper_bound = [ensemble_prediction + std_dev] * days_ahead
            lower_bound = [ensemble_prediction - std_dev] * days_ahead
            
            fig.add_trace(
                go.Scatter(
                    x=future_dates + future_dates[::-1],
                    y=upper_bound + lower_bound[::-1],
                    fill='toself',
                    fillcolor='rgba(5, 150, 105, 0.15)',  # Match new green
                    line=dict(color='rgba(5, 150, 105, 0.3)', width=1),
                    name='Confidence Range',
                    showlegend=True,
                    hoverinfo='skip'
                )
            )
        
        # Add current price marker - prominent
        fig.add_trace(
            go.Scatter(
                x=[last_date],
                y=[current_price],
                name='Current Price',
                mode='markers+text',
                marker=dict(size=14, color='#2563EB', symbol='circle', 
                          line=dict(color='white', width=3)),  # Match historical color
                text=[f'${current_price:.2f}'],
                textposition='top center',
                textfont=dict(size=12, color='#2563EB', family='Arial Black'),
                hovertemplate='<b>Current Price</b><br>$%{y:.2f}<extra></extra>'
            )
        )
        
        # Add predicted price marker - prominent
        fig.add_trace(
            go.Scatter(
                x=[future_dates[-1]],
                y=[ensemble_prediction],
                name='Target Price',
                mode='markers+text',
                marker=dict(size=14, color='#059669', symbol='star', 
                          line=dict(color='white', width=3)),  # Match prediction color
                text=[f'${ensemble_prediction:.2f}'],
                textposition='top center',
                textfont=dict(size=12, color='#059669', family='Arial Black'),
                hovertemplate='<b>Predicted Price</b><br>$%{y:.2f}<extra></extra>'
            )
        )
        
        # Calculate price change
        price_change = ensemble_prediction - current_price
        price_change_pct = (price_change / current_price) * 100
        
        # Add vertical line at current date (use shape to avoid pandas Timestamp arithmetic)
        fig.add_shape(
            type="line",
            xref="x", yref="paper",
            x0=last_date, x1=last_date,
            y0=0, y1=1,
            line=dict(color="gray", width=1, dash="dash"),
            opacity=0.5
        )
        # Add annotation for the vertical line
        fig.add_annotation(
            x=last_date, xref="x",
            y=1.02, yref="paper",
            text="Today",
            showarrow=False,
            font=dict(color="#6B7280")
        )
        
        # Determine color based on prediction
        arrow_color = '#059669' if price_change > 0 else '#DC2626'  # Match new colors
        arrow_symbol = '↑' if price_change > 0 else '↓'
        
        # Add clean annotation box
        fig.add_annotation(
            xref="paper", yref="paper",
            x=0.98, y=0.98,
            xanchor='right', yanchor='top',
            text=f"<b>{arrow_symbol} {abs(price_change_pct):.2f}%</b><br>" +
                 f"Expected: ${ensemble_prediction:.2f}<br>" +
                 f"Change: ${price_change:+.2f}",
            showarrow=False,
            bgcolor=arrow_color,
            bordercolor="white",
            borderwidth=2,
            font=dict(size=13, color="white", family="Arial"),
            opacity=0.9,
            borderpad=10
        )
        
        # Update layout - clean and modern
        fig.update_layout(
            title=dict(
                text=f'<b>📈 {days_ahead}-Day Price Forecast</b>',
                font=dict(size=22, color='#1F2937'),
                x=0.5,
                xanchor='center'
            ),
            xaxis=dict(
                title=dict(
                    text='<b>Date</b>',
                    font=dict(size=14, color='#4B5563')
                ),
                showgrid=True,
                gridwidth=1,
                gridcolor='rgba(0,0,0,0.08)',
                zeroline=False,
                tickfont=dict(size=11, color='#4B5563')
            ),
            yaxis=dict(
                title=dict(
                    text='<b>Price ($)</b>',
                    font=dict(size=14, color='#4B5563')
                ),
                showgrid=True,
                gridwidth=1,
                gridcolor='rgba(0,0,0,0.08)',
                zeroline=False,
                tickfont=dict(size=11, color='#4B5563')
            ),
            hovermode='x unified',
            template='plotly_white',
            height=550,
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5,
                bgcolor='rgba(255,255,255,0.9)',
                bordercolor='#E5E7EB',
                borderwidth=1,
                font=dict(size=12, color='#4B5563')
            ),
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',  # Pure white for better contrast
            margin=dict(l=60, r=60, t=80, b=80)
        )
        
        return fig
    
    @staticmethod
    def create_performance_chart(performance_metrics: pd.DataFrame) -> go.Figure:
        """
        Create chart showing model performance metrics
        
        Args:
            performance_metrics: DataFrame with performance metrics
            
        Returns:
            Plotly figure
        """
        fig = make_subplots(
            rows=1, cols=3,
            subplot_titles=['<b>Mean Absolute Error</b>', '<b>R² Score</b>', '<b>MAPE (%)</b>'],
            specs=[[{"secondary_y": False}, {"secondary_y": False}, {"secondary_y": False}]]
        )
        
        models = performance_metrics.index
        
        # MAE
        fig.add_trace(
            go.Bar(x=models, y=performance_metrics['test_mae'],
                  name='MAE', marker_color='#3B82F6',  # Better blue
                  marker_line_color='white', marker_line_width=1),
            row=1, col=1
        )
        
        # R² Score
        fig.add_trace(
            go.Bar(x=models, y=performance_metrics['test_r2'],
                  name='R²', marker_color='#10B981',  # Better green
                  marker_line_color='white', marker_line_width=1),
            row=1, col=2
        )
        
        # MAPE
        fig.add_trace(
            go.Bar(x=models, y=performance_metrics['test_mape'],
                  name='MAPE', marker_color='#F59E0B',  # Better yellow/orange
                  marker_line_color='white', marker_line_width=1),
            row=1, col=3
        )
        
        fig.update_layout(
            title=dict(
                text='<b>📊 Model Performance Comparison</b>',
                font=dict(size=18, color='#1F2937'),
                x=0.5,
                xanchor='center'
            ),
            showlegend=False,
            height=450,
            template='plotly_white',
            plot_bgcolor='white',
            paper_bgcolor='white',
            font=dict(color='#1F2937', family='Arial'),
            margin=dict(l=40, r=40, t=60, b=40)
        )
        
        return fig
    
    @staticmethod
    def create_signal_gauge(signal_value: float, recommendation: str) -> go.Figure:
        """
        Create gauge chart for trading signal
        
        Args:
            signal_value: Signal value (-1 to 1)
            recommendation: Trading recommendation
            
        Returns:
            Plotly figure
        """
        # Normalize signal to 0-100 scale
        gauge_value = (signal_value + 1) * 50
        
        fig = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=gauge_value,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': f"<b>Trading Signal</b><br><span style='font-size:14px'>{recommendation}</span>",
                   'font': {'size': 16, 'color': '#1F2937'}},
            delta={'reference': 50, 'font': {'size': 12}},
            gauge={
                'axis': {'range': [0, 100], 'tickfont': {'size': 12, 'color': '#4B5563'}},
                'bar': {'color': "#2563EB", 'thickness': 0.8},
                'steps': [
                    {'range': [0, 20], 'color': "#DC2626"},
                    {'range': [20, 40], 'color': "#EF4444"},
                    {'range': [40, 60], 'color': "#F59E0B"},
                    {'range': [60, 80], 'color': "#10B981"},
                    {'range': [80, 100], 'color': "#059669"}
                ],
                'threshold': {
                    'line': {'color': "#1F2937", 'width': 4},
                    'thickness': 0.8,
                    'value': gauge_value
                }
            },
            number={'font': {'size': 18, 'color': '#1F2937'}}
        ))
        
        fig.update_layout(
            height=350,
            template='plotly_white',
            plot_bgcolor='white',
            paper_bgcolor='white',
            font=dict(color='#1F2937', family='Arial'),
            margin=dict(l=20, r=20, t=60, b=20)
        )
        
        return fig
    
    @staticmethod
    def create_sentiment_chart(sentiment_df: pd.DataFrame) -> go.Figure:
        """
        Create chart showing sentiment analysis with better contrast

        Args:
            sentiment_df: DataFrame with sentiment data

        Returns:
            Plotly figure
        """
        # Count sentiments
        sentiment_counts = sentiment_df['Sentiment'].value_counts()

        # Better colors with good contrast for text
        colors = {
            'Positive': '#10B981',  # Green with good contrast
            'Negative': '#EF4444',  # Red with good contrast
            'Neutral': '#6B7280'    # Gray with good contrast
        }

        # Map colors based on sentiment
        pie_colors = [colors.get(sentiment, '#6B7280') for sentiment in sentiment_counts.index]

        fig = go.Figure(data=[
            go.Pie(
                labels=sentiment_counts.index,
                values=sentiment_counts.values,
                marker=dict(
                    colors=pie_colors,
                    line=dict(color='white', width=2)  # White border for better separation
                ),
                hole=0.3,
                textinfo='label+percent+value',  # Show label, percentage, and count
                textfont=dict(size=14, color='white', family='Arial Black'),  # White text for contrast
                textposition='inside',
                hovertemplate='<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>'
            )
        ])

        fig.update_layout(
            title=dict(
                text='<b>📊 News Sentiment Distribution</b>',
                font=dict(size=18, color='#1F2937'),
                x=0.5,
                xanchor='center'
            ),
            height=450,
            template='plotly_white',
            plot_bgcolor='white',
            paper_bgcolor='white',
            font=dict(color='#1F2937', family='Arial')
        )

        return fig
