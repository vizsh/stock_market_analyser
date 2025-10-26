"""
Main Streamlit Application
Stock Market Analysis Dashboard
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import logging

# Import custom modules
from data_collector import DataCollector
from technical_indicators import TechnicalIndicators
from predictive_models import PredictiveModels
from sentiment_analysis import SentimentAnalyzer
from trading_signals import TradingSignals
from visualization import Visualizer
from stock_search import StockSearch
from config import MODEL_CONFIG, SIGNAL_WEIGHTS, DATA_CONFIG

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="Stock Market Analysis",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .buy-signal {
        color: green;
        font-weight: bold;
    }
    .sell-signal {
        color: red;
        font-weight: bold;
    }
    .hold-signal {
        color: orange;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables"""
    if 'data_loaded' not in st.session_state:
        st.session_state.data_loaded = False
    if 'models_trained' not in st.session_state:
        st.session_state.models_trained = False


def load_data(symbol: str, period: str):
    """Load and process stock data"""
    try:
        with st.spinner('Fetching stock data...'):
            # Collect data
            collector = DataCollector(symbol, period)
            df = collector.fetch_data()
            df = collector.preprocess_data()
            
            # Add technical indicators
            df = TechnicalIndicators.calculate_all(df)
            
            # Store in session state
            st.session_state.df = df
            st.session_state.collector = collector
            st.session_state.data_loaded = True
            
            return df, collector
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None, None


def train_models(df: pd.DataFrame):
    """Train predictive models"""
    try:
        with st.spinner('Training predictive models... This may take a few minutes.'):
            # Prepare data
            collector = st.session_state.collector
            X, y = collector.prepare_features(df)
            X_train, X_test, y_train, y_test = collector.split_data(X, y)
            
            # Train models
            models = PredictiveModels(config=MODEL_CONFIG)
            models.train(X_train, y_train, X_test, y_test)
            
            # Store in session state
            st.session_state.models = models
            st.session_state.X_test = X_test
            st.session_state.y_test = y_test
            st.session_state.models_trained = True
            
            return models
    except Exception as e:
        st.error(f"Error training models: {str(e)}")
        return None


def main():
    """Main application"""
    initialize_session_state()
    
    # Header
    st.markdown('<div class="main-header">📈 Stock Market Analysis Dashboard</div>', 
                unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Stock search with autocomplete
        st.subheader("🔍 Stock Search")
        search_query = st.text_input(
            "Search Stock", 
            value="", 
            placeholder="Type to search (e.g., Apple, TCS, HDFC)...",
            help="Search by company name or symbol"
        )
        
        # Show search results
        if search_query:
            search_results = StockSearch.search(search_query, limit=10)
            if search_results:
                st.write("**Search Results:**")
                selected_stock = st.radio(
                    "Select a stock:",
                    options=[r['symbol'] for r in search_results],
                    format_func=lambda x: next((r['display'] for r in search_results if r['symbol'] == x), x),
                    key="stock_selector"
                )
                symbol = selected_stock
            else:
                st.warning("No matching stocks found. Try: AAPL, TCS.NS, RELIANCE.NS")
                symbol = st.text_input("Or enter symbol manually:", value="AAPL")
        else:
            # Quick select popular stocks
            st.write("**Popular Stocks:**")
            stock_category = st.selectbox(
                "Category",
                options=["US Tech", "US Finance", "Indian Stocks", "Manual Entry"],
                key="category_selector"
            )
            
            if stock_category == "US Tech":
                symbol = st.selectbox(
                    "Select Stock",
                    options=["AAPL", "MSFT", "GOOGL", "AMZN", "META", "TSLA", "NVDA"],
                    format_func=lambda x: f"{x} - {StockSearch.get_stock_info(x)['name'] if StockSearch.get_stock_info(x) else x}"
                )
            elif stock_category == "US Finance":
                symbol = st.selectbox(
                    "Select Stock",
                    options=["JPM", "BAC", "V", "MA", "GS", "MS"],
                    format_func=lambda x: f"{x} - {StockSearch.get_stock_info(x)['name'] if StockSearch.get_stock_info(x) else x}"
                )
            elif stock_category == "Indian Stocks":
                symbol = st.selectbox(
                    "Select Stock",
                    options=["TCS.NS", "INFY.NS", "RELIANCE.NS", "HDFCBANK.NS", "ICICIBANK.NS", 
                            "SBIN.NS", "ITC.NS", "WIPRO.NS", "TATAMOTORS.NS", "BHARTIARTL.NS"],
                    format_func=lambda x: f"{x} - {StockSearch.get_stock_info(x)['name'] if StockSearch.get_stock_info(x) else x}"
                )
            else:
                symbol = st.text_input("Enter Symbol", value="AAPL", help="e.g., AAPL, TCS.NS, RELIANCE.NS")
        
        st.divider()
        
        # Period selection
        period = st.selectbox(
            "Data Period",
            options=['1y', '2y', '5y', 'max'],
            index=1,
            help="Select historical data period"
        )
        
        # Prediction days
        prediction_days = st.slider(
            "Prediction Days Ahead",
            min_value=1,
            max_value=30,
            value=5,
            help="Number of days to predict ahead"
        )
        
        # Load data button
        if st.button("🔄 Load Data", type="primary"):
            df, collector = load_data(symbol.upper(), period)
            if df is not None:
                st.success("✅ Data loaded successfully!")
        
        # Train models button
        if st.session_state.data_loaded:
            if st.button("🤖 Train Models", type="primary"):
                models = train_models(st.session_state.df)
                if models is not None:
                    st.success("✅ Models trained successfully!")
        
        st.divider()
        
        # Technical indicators toggles
        st.subheader("📊 Chart Indicators")
        show_sma = st.checkbox("Moving Averages", value=True)
        show_bollinger = st.checkbox("Bollinger Bands", value=True)
        show_volume = st.checkbox("Volume", value=True)
        show_rsi = st.checkbox("RSI", value=True)
        show_macd = st.checkbox("MACD", value=True)
    
    # Main content
    if not st.session_state.data_loaded:
        st.info("👈 Use the search box or select from popular stocks, then click 'Load Data' to begin analysis.")
        
        # Show example stocks
        st.subheader("🌟 Popular Stocks to Analyze")
        
        # US Stocks
        st.write("**🇺🇸 US Stocks:**")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Apple", "AAPL")
            st.metric("Microsoft", "MSFT")
        with col2:
            st.metric("Google", "GOOGL")
            st.metric("Amazon", "AMZN")
        with col3:
            st.metric("Tesla", "TSLA")
            st.metric("NVIDIA", "NVDA")
        with col4:
            st.metric("Meta", "META")
            st.metric("Netflix", "NFLX")
        
        st.divider()
        
        # Indian Stocks
        st.write("**🇮🇳 Indian Stocks (NSE):**")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("TCS", "TCS.NS")
            st.metric("Infosys", "INFY.NS")
        with col2:
            st.metric("Reliance", "RELIANCE.NS")
            st.metric("HDFC Bank", "HDFCBANK.NS")
        with col3:
            st.metric("ICICI Bank", "ICICIBANK.NS")
            st.metric("SBI", "SBIN.NS")
        with col4:
            st.metric("ITC", "ITC.NS")
            st.metric("Bharti Airtel", "BHARTIARTL.NS")
        
        st.info("💡 **Tip:** For Indian stocks, use .NS suffix for NSE (e.g., TCS.NS) or .BO for BSE (e.g., TCS.BO)")
        
        return
    
    # Display stock information
    df = st.session_state.df
    collector = st.session_state.collector
    stock_info = collector.get_stock_info()
    
    # Stock header
    st.header(f"{stock_info['name']} ({stock_info['symbol']})")
    
    # Key metrics
    col1, col2, col3, col4, col5 = st.columns(5)
    
    current_price = df['Close'].iloc[-1]
    prev_price = df['Close'].iloc[-2]
    price_change = current_price - prev_price
    price_change_pct = (price_change / prev_price) * 100
    
    with col1:
        st.metric("Current Price", f"${current_price:.2f}", 
                 f"{price_change:+.2f} ({price_change_pct:+.2f}%)")
    with col2:
        st.metric("Market Cap", f"${stock_info['market_cap']/1e9:.2f}B")
    with col3:
        st.metric("P/E Ratio", f"{stock_info['pe_ratio']:.2f}")
    with col4:
        st.metric("52W High", f"${stock_info['52w_high']:.2f}")
    with col5:
        st.metric("52W Low", f"${stock_info['52w_low']:.2f}")
    
    st.divider()
    
    # Tabs for different sections
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📈 Price Chart", 
        "🤖 Predictions", 
        "💭 Sentiment", 
        "🎯 Trading Signals",
        "📊 Performance"
    ])
    
    # Tab 1: Price Chart
    with tab1:
        st.subheader("Interactive Price Chart")
        
        show_indicators = {
            'sma': show_sma,
            'bollinger': show_bollinger,
            'volume': show_volume,
            'rsi': show_rsi,
            'macd': show_macd
        }
        
        fig = Visualizer.create_candlestick_chart(df, show_indicators=show_indicators)
        st.plotly_chart(fig, use_container_width=True)
        
        # Technical indicators summary
        st.subheader("Technical Indicators Summary")
        tech_signals = TechnicalIndicators.get_signal_strength(df)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("RSI", f"{df['RSI'].iloc[-1]:.2f}", 
                     "Oversold" if df['RSI'].iloc[-1] < 30 else "Overbought" if df['RSI'].iloc[-1] > 70 else "Neutral")
        with col2:
            st.metric("MACD Signal", "Bullish" if tech_signals['macd'] > 0 else "Bearish")
        with col3:
            st.metric("MA Trend", "Bullish" if tech_signals['ma'] > 0 else "Bearish")
    
    # Tab 2: Predictions
    with tab2:
        st.subheader("🔮 Price Predictions & Future Outlook")
        
        if not st.session_state.models_trained:
            st.warning("⚠️ Please train the models first using the sidebar button.")
        else:
            models = st.session_state.models
            
            # Make predictions
            X_latest = df[st.session_state.X_test.columns].tail(100)
            predictions = models.predict(X_latest, days_ahead=prediction_days)
            
            # Ensemble prediction
            ensemble_pred = models.get_ensemble_prediction(predictions)
            confidence = models.get_prediction_confidence(predictions)
            
            # Display predictions
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Ensemble Prediction", f"${ensemble_pred:.2f}",
                         f"{((ensemble_pred - current_price) / current_price * 100):+.2f}%")
            with col2:
                st.metric("Confidence", f"{confidence*100:.1f}%")
            with col3:
                expected_return = ((ensemble_pred - current_price) / current_price) * 100
                st.metric("Expected Return", f"{expected_return:+.2f}%")
            
            st.divider()
            
            # Visual prediction chart
            st.markdown("### 📈 Visual Price Prediction")
            st.caption(f"Showing last 30 days of historical data and {prediction_days}-day prediction")
            fig_future = Visualizer.create_future_prediction_chart(
                df, current_price, ensemble_pred, predictions, prediction_days
            )
            st.plotly_chart(fig_future, use_container_width=True)
            
            st.divider()
            
            # Individual model predictions
            st.markdown("### 🤖 Individual Model Predictions")
            pred_df = pd.DataFrame({
                'Model': [k.replace('_', ' ').title() for k in predictions.keys()],
                'Prediction': [f"${v[-1]:.2f}" for v in predictions.values()],
                'Change': [f"{((v[-1] - current_price) / current_price * 100):+.2f}%" 
                          for v in predictions.values()]
            })
            st.dataframe(pred_df, use_container_width=True)
            
            # Model performance
            st.markdown("### 📊 Model Performance Metrics")
            perf_df = models.get_performance_summary()
            st.dataframe(perf_df.style.format({
                'train_mae': '{:.4f}',
                'test_mae': '{:.4f}',
                'train_r2': '{:.4f}',
                'test_r2': '{:.4f}',
                'train_mape': '{:.2f}%',
                'test_mape': '{:.2f}%'
            }), use_container_width=True)
            
            # Performance chart
            fig_perf = Visualizer.create_performance_chart(perf_df)
            st.plotly_chart(fig_perf, use_container_width=True)
            
            st.divider()
            
            # Historical Returns Calculator
            st.markdown("### 💰 Historical Returns Calculator")
            st.caption("See what your investment would be worth if you had invested in the past")
            
            col1, col2 = st.columns(2)
            with col1:
                investment_amount = st.number_input(
                    "Investment Amount ($)",
                    min_value=100,
                    max_value=1000000,
                    value=10000,
                    step=1000,
                    help="How much would you have invested?"
                )
            with col2:
                years_back = st.selectbox(
                    "Years Ago",
                    options=[1, 2, 3, 5, 10, 15, 20],
                    index=2,
                    help="How many years back?"
                )
            
            if st.button("📊 Calculate Returns", type="primary"):
                with st.spinner("Calculating historical returns..."):
                    returns_data = collector.calculate_historical_returns(investment_amount, years_back)
                    
                    if returns_data:
                        # Display results in attractive cards
                        st.markdown("#### 📈 Investment Results")
                        
                        # Main metrics
                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            st.metric(
                                "Initial Investment",
                                f"${returns_data['investment_amount']:,.0f}",
                                f"{returns_data['shares_bought']:.2f} shares"
                            )
                        with col2:
                            st.metric(
                                "Current Value",
                                f"${returns_data['final_value']:,.0f}",
                                f"{returns_data['total_return_pct']:+.2f}%"
                            )
                        with col3:
                            profit_color = "normal" if returns_data['total_return'] >= 0 else "inverse"
                            st.metric(
                                "Total Profit/Loss",
                                f"${returns_data['total_return']:+,.0f}",
                                delta_color=profit_color
                            )
                        with col4:
                            st.metric(
                                "CAGR",
                                f"{returns_data['cagr']:+.2f}%",
                                "per year"
                            )
                        
                        st.divider()
                        
                        # Detailed breakdown
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.markdown("##### 📊 Investment Details")
                            st.write(f"**Period:** {returns_data['start_date']} to {returns_data['end_date']}")
                            st.write(f"**Actual Duration:** {returns_data['actual_years']} years")
                            st.write(f"**Initial Price:** ${returns_data['initial_price']:,.2f}")
                            st.write(f"**Current Price:** ${returns_data['final_price']:,.2f}")
                            st.write(f"**Price Change:** {((returns_data['final_price'] - returns_data['initial_price']) / returns_data['initial_price'] * 100):+.2f}%")
                        
                        with col2:
                            st.markdown("##### 📈 Peak & Valley")
                            st.write(f"**Highest Price:** ${returns_data['highest_price']:,.2f}")
                            st.write(f"**Peak Value:** ${returns_data['max_value']:,.0f}")
                            st.write(f"**Max Gain:** ${returns_data['max_gain']:+,.0f}")
                            st.write(f"**Lowest Price:** ${returns_data['lowest_price']:,.2f}")
                            st.write(f"**Valley Value:** ${returns_data['min_value']:,.0f}")
                            st.write(f"**Max Loss:** ${returns_data['max_loss']:+,.0f}")
                        
                        # Summary message
                        if returns_data['total_return'] > 0:
                            st.success(
                                f"✅ If you had invested **${investment_amount:,.0f}** in {symbol} "
                                f"**{years_back} years ago**, it would be worth **${returns_data['final_value']:,.0f}** today. "
                                f"That's a profit of **${returns_data['total_return']:,.0f}** "
                                f"({returns_data['total_return_pct']:.2f}% return) with a CAGR of **{returns_data['cagr']:.2f}%**!"
                            )
                        else:
                            st.error(
                                f"⚠️ If you had invested **${investment_amount:,.0f}** in {symbol} "
                                f"**{years_back} years ago**, it would be worth **${returns_data['final_value']:,.0f}** today. "
                                f"That's a loss of **${abs(returns_data['total_return']):,.0f}** "
                                f"({returns_data['total_return_pct']:.2f}% return)."
                            )
                    else:
                        st.error(f"Unable to calculate returns for {years_back} years back. Data may not be available.")
    
    # Tab 3: Enhanced Sentiment Analysis with Impact Prediction
    with tab3:
        st.subheader("📰 News Sentiment & Stock Impact Analysis")
        st.caption("Powered by NewsAPI - Real-time news analysis with ML-based impact prediction")
        
        with st.spinner("Fetching and analyzing news from NewsAPI..."):
            sentiment_analyzer = SentimentAnalyzer(symbol)
            sentiment_analyzer.fetch_news(num_articles=15)
            overall_sentiment = sentiment_analyzer.get_overall_sentiment()
            impact_report = sentiment_analyzer.get_impact_report()
            sentiment_df = sentiment_analyzer.get_detailed_summary()
        
        # Overall Impact Assessment
        st.markdown("### 📊 Overall Market Impact")
        col1, col2, col3, col4, col5 = st.columns(5)
        with col1:
            sentiment_val = overall_sentiment['average_sentiment']
            st.metric("Sentiment Score", f"{sentiment_val:.3f}",
                     delta=f"{abs(sentiment_val):.2f} strength")
        with col2:
            st.metric("Impact Level", overall_sentiment['overall_impact'])
        with col3:
            st.metric("Confidence", f"{overall_sentiment['confidence']:.0f}%")
        with col4:
            st.metric("Articles", overall_sentiment['num_articles'])
        with col5:
            positive_pct = overall_sentiment['positive_ratio'] * 100
            st.metric("Positive News", f"{positive_pct:.0f}%")
        
        # Market Outlook
        st.markdown("### 🎯 Market Outlook")
        outlook = overall_sentiment['market_outlook']
        if 'Bullish' in outlook:
            st.success(f"🟢 {outlook}")
        elif 'Bearish' in outlook:
            st.error(f"🔴 {outlook}")
        else:
            st.info(f"🟡 {outlook}")
        
        # Recommendation
        st.markdown("### 💡 AI Recommendation")
        recommendation = impact_report['recommendation']
        if '🟢' in recommendation:
            st.success(recommendation)
        elif '🔴' in recommendation:
            st.error(recommendation)
        else:
            st.warning(recommendation)
        
        st.divider()
        
        # Key Factors Analysis
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.markdown("### 🔑 Key Factors Detected")
            if impact_report['key_factors']:
                for factor, count in list(impact_report['key_factors'].items())[:5]:
                    st.write(f"**{factor}:** {count} mention(s)")
            else:
                st.write("No specific factors identified")
            
            # Sentiment distribution pie chart
            st.markdown("### 📈 Sentiment Distribution")
            fig_sent = Visualizer.create_sentiment_chart(sentiment_df)
            st.plotly_chart(fig_sent, use_container_width=True)
        
        with col2:
            # Top positive news
            st.markdown("### 🟢 Most Positive News")
            if impact_report['top_positive_news']:
                for i, news in enumerate(impact_report['top_positive_news'][:3], 1):
                    # Find full article details
                    full_article = next((a for a in sentiment_analyzer.analyzed_articles 
                                       if a['title'] == news['title']), None)
                    if full_article:
                        with st.expander(f"#{i} - Score: {news['score']:.2f} | Impact: {news['impact']}"):
                            st.write(f"**{news['title']}**")
                            st.write(f"*{full_article['impact_explanation']}*")
                            if full_article['url']:
                                st.markdown(f"[🔗 Read Full Article]({full_article['url']})")
            else:
                st.write("No positive news found")
            
            # Top negative news
            st.markdown("### 🔴 Most Negative News")
            if impact_report['top_negative_news']:
                for i, news in enumerate(impact_report['top_negative_news'][:3], 1):
                    # Find full article details
                    full_article = next((a for a in sentiment_analyzer.analyzed_articles 
                                       if a['title'] == news['title']), None)
                    if full_article:
                        with st.expander(f"#{i} - Score: {news['score']:.2f} | Impact: {news['impact']}"):
                            st.write(f"**{news['title']}**")
                            st.write(f"*{full_article['impact_explanation']}*")
                            if full_article['url']:
                                st.markdown(f"[🔗 Read Full Article]({full_article['url']})")
        
        st.divider()
        
        # Detailed news analysis table
        st.markdown("### 📋 Detailed News Analysis")
        st.caption("Each article analyzed for sentiment and predicted stock impact")
        st.dataframe(
            sentiment_df.style.background_gradient(subset=['Score'], cmap='RdYlGn', vmin=-1, vmax=1),
            use_container_width=True,
            height=400
        )
    
    # Tab 4: Trading Signals
    with tab4:
        st.subheader("Trading Signals & Recommendations")
        
        if not st.session_state.models_trained:
            st.warning("⚠️ Please train the models first to generate trading signals.")
        else:
            # Get all signals
            tech_signals = TechnicalIndicators.get_signal_strength(df)
            sentiment_analyzer = SentimentAnalyzer(symbol)
            sentiment_signal = sentiment_analyzer.get_sentiment_signal()
            
            # Prediction signal
            models = st.session_state.models
            X_latest = df[st.session_state.X_test.columns].tail(100)
            predictions = models.predict(X_latest)
            ensemble_pred = models.get_ensemble_prediction(predictions)
            prediction_signal = (ensemble_pred - current_price) / current_price
            prediction_signal = max(-1, min(1, prediction_signal * 10))  # Normalize
            
            # Generate trading signal
            signal_generator = TradingSignals(weights=SIGNAL_WEIGHTS)
            signal_result = signal_generator.generate_signal(
                tech_signals, sentiment_signal, prediction_signal,
                current_price, ensemble_pred
            )
            
            # Display signal gauge
            col1, col2 = st.columns([1, 2])
            with col1:
                fig_gauge = Visualizer.create_signal_gauge(
                    signal_result['signal'],
                    signal_result['recommendation']
                )
                st.plotly_chart(fig_gauge, use_container_width=True)
            
            with col2:
                st.subheader("Signal Breakdown")
                
                # Signal components
                components = signal_result['components']
                comp_df = pd.DataFrame({
                    'Component': ['Technical', 'Sentiment', 'Prediction'],
                    'Signal': [components['technical']['signal'],
                              components['sentiment']['signal'],
                              components['prediction']['signal']],
                    'Weight': [f"{components['technical']['weight']*100:.0f}%",
                              f"{components['sentiment']['weight']*100:.0f}%",
                              f"{components['prediction']['weight']*100:.0f}%"],
                    'Contribution': [components['technical']['contribution'],
                                   components['sentiment']['contribution'],
                                   components['prediction']['contribution']]
                })
                st.dataframe(comp_df, use_container_width=True)
                
                st.metric("Overall Confidence", f"{signal_result['confidence']*100:.1f}%")
            
            # Explanation
            st.subheader("Analysis Explanation")
            st.markdown(signal_result['explanation'])
            
            # Risk metrics
            st.subheader("Risk Management")
            risk = signal_result['risk_metrics']
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Expected Return", f"{risk['expected_return_pct']:.2f}%")
            with col2:
                st.metric("Stop Loss", f"${risk['stop_loss']:.2f}")
            with col3:
                st.metric("Take Profit", f"${risk['take_profit']:.2f}")
            with col4:
                st.metric("Risk/Reward", f"{risk['risk_reward_ratio']:.2f}")
            
            # Position sizing
            st.subheader("Position Sizing Calculator")
            col1, col2 = st.columns(2)
            with col1:
                portfolio_value = st.number_input("Portfolio Value ($)", 
                                                 value=10000, min_value=100, step=1000)
            with col2:
                risk_per_trade = st.slider("Risk Per Trade (%)", 
                                          min_value=0.5, max_value=5.0, value=2.0, step=0.5) / 100
            
            position = signal_generator.calculate_position_size(
                portfolio_value, risk_per_trade, current_price, risk['stop_loss']
            )
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Shares to Buy", position['num_shares'])
            with col2:
                st.metric("Position Value", f"${position['position_value']:.2f}")
            with col3:
                st.metric("Portfolio %", f"{position['position_pct']:.2f}%")
    
    # Tab 5: Performance
    with tab5:
        st.subheader("Historical Performance Analysis")
        
        # Calculate returns
        df['Daily_Return'] = df['Close'].pct_change()
        df['Cumulative_Return'] = (1 + df['Daily_Return']).cumprod() - 1
        
        # Performance metrics
        total_return = df['Cumulative_Return'].iloc[-1] * 100
        annual_return = ((1 + df['Cumulative_Return'].iloc[-1]) ** (252 / len(df)) - 1) * 100
        volatility = df['Daily_Return'].std() * np.sqrt(252) * 100
        sharpe_ratio = (annual_return - 2) / volatility if volatility > 0 else 0  # Assuming 2% risk-free rate
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Return", f"{total_return:.2f}%")
        with col2:
            st.metric("Annual Return", f"{annual_return:.2f}%")
        with col3:
            st.metric("Volatility", f"{volatility:.2f}%")
        with col4:
            st.metric("Sharpe Ratio", f"{sharpe_ratio:.2f}")
        
        # Cumulative returns chart
        import plotly.express as px
        fig_returns = px.line(df, y='Cumulative_Return', 
                             title='Cumulative Returns Over Time')
        fig_returns.update_layout(yaxis_title='Cumulative Return', 
                                 xaxis_title='Date',
                                 template='plotly_white')
        st.plotly_chart(fig_returns, use_container_width=True)
        
        # Distribution of returns
        fig_dist = px.histogram(df, x='Daily_Return', nbins=50,
                               title='Distribution of Daily Returns')
        fig_dist.update_layout(xaxis_title='Daily Return', 
                              yaxis_title='Frequency',
                              template='plotly_white')
        st.plotly_chart(fig_dist, use_container_width=True)
    
    # Footer
    st.divider()
    st.markdown("""
    <div style='text-align: center; color: gray;'>
        <p>⚠️ <b>Disclaimer:</b> This tool is for educational purposes only. 
        Not financial advice. Always do your own research before making investment decisions.</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
