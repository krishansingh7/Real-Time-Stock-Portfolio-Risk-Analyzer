# import streamlit as st
# import sys
# from pathlib import Path

# # Add project root to path
# sys.path.insert(0, str(Path(__file__).parent.parent))

# from src.data.data_loader import loader
# from src.data.data_fetcher import fetcher
# from src.features.feature_calculator import calculator
# from src.risk.risk_calculator import risk_calc
# import plotly.graph_objects as go
# import pandas as pd

# st.set_page_config(page_title="Portfolio Risk Analyzer", layout="wide", page_icon="📊")

# # Sidebar
# st.sidebar.title("⚙️ Settings")
# stocks = st.sidebar.multiselect(
#     "Select Stocks",
#     ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "TCS", "SBI", "NVDA", "HDFC"],
#     default=["AAPL", "GOOGL", "MSFT"]
# )

# days = st.sidebar.slider("Historical Days", 30, 365, 365)

# if st.sidebar.button("🚀 Run Analysis"):
#     with st.spinner("Analyzing portfolio..."):
#         # Load data
#         historical_data = loader.download_historical_data(stocks, days=days)
#         features = calculator.calculate_features_parallel(historical_data)
#         quotes = fetcher.get_quotes_batch(stocks)
        
#         # Calculate risk
#         correlation = risk_calc.calculate_correlation_matrix(features)
#         volatility = risk_calc.calculate_volatility(features)
#         portfolio_risk = risk_calc.calculate_portfolio_risk(features)
        
#         # Display results
#         st.title("📊 Portfolio Risk Analysis Dashboard")
        
#         # Real-time prices
#         col1, col2, col3 = st.columns(3)
        
#         for i, stock in enumerate(stocks):
#             col = [col1, col2, col3][i % 3]
#             if quotes.get(stock):
#                 q = quotes[stock]
#                 price = q.get('price', 0)
#                 change = q.get('change_percent', 0)
                
#                 col.metric(
#                     label=stock,
#                     value=f"${price:.2f}",
#                     delta=f"{change:.2f}%"
#                 )
        
#         # Volatility chart
#         st.subheader("📈 Volatility by Stock")
#         vol_df = pd.DataFrame({
#             'Stock': list(volatility.keys()),
#             'Volatility': list(volatility.values())
#         })
        
#         fig = go.Figure(data=[
#             go.Bar(x=vol_df['Stock'], y=vol_df['Volatility'])
#         ])
#         st.plotly_chart(fig, use_container_width=True)
        
#         # Risk metrics
#         st.subheader("⚠️ Risk Metrics")
#         col1, col2, col3, col4 = st.columns(4)
#         col1.metric("Expected Return", f"{portfolio_risk.get('mean_return', 0):.2f}%")
#         col2.metric("Volatility", f"{portfolio_risk.get('std_return', 0):.2f}%")
#         col3.metric("VaR (95%)", f"{portfolio_risk.get('var_95', 0):.2f}")
#         col4.metric("VaR (99%)", f"{portfolio_risk.get('var_99', 0):.2f}")


# import streamlit as st
# import sys
# from pathlib import Path
# import pandas as pd
# import plotly.graph_objects as go
# import plotly.express as px
# from datetime import datetime
# import time

# # Add project root to path
# sys.path.insert(0, str(Path(__file__).parent.parent))

# from src.data.data_loader import loader
# from src.data.data_fetcher import fetcher
# from src.features.feature_calculator import calculator
# from src.risk.risk_calculator import risk_calc
# from config.config import config

# # Page configuration
# st.set_page_config(
#     page_title="Portfolio Risk Analyzer",
#     page_icon="📊",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Custom CSS
# st.markdown("""
# <style>
#     .main-header {
#         font-size: 3rem;
#         font-weight: bold;
#         text-align: center;
#         background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         margin-bottom: 2rem;
#     }
#     .metric-card {
#         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#         padding: 1.5rem;
#         border-radius: 10px;
#         color: white;
#         box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
#     }
#     .stMetric {
#         background-color: #f8f9fa;
#         padding: 1rem;
#         border-radius: 8px;
#         box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
#     }
# </style>
# """, unsafe_allow_html=True)

# # Initialize session state
# if 'analysis_run' not in st.session_state:
#     st.session_state.analysis_run = False
# if 'results' not in st.session_state:
#     st.session_state.results = {}

# # Header
# st.markdown('<h1 class="main-header">📊 Portfolio Risk Analyzer</h1>', unsafe_allow_html=True)
# st.markdown("### AI-Powered Portfolio Risk Analysis with HPC")

# # Sidebar
# with st.sidebar:
#     st.image("https://via.placeholder.com/150x50/667eea/ffffff?text=HPC+Finance", use_column_width=True)
#     st.markdown("---")
    
#     st.subheader("⚙️ Configuration")
    
#     # Stock selection
#     all_stocks = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "TCS", "SBI", "NVDA", "HDFC"]
#     selected_stocks = st.multiselect(
#         "Select Stocks",
#         all_stocks,
#         default=config.stocks[:5],
#         help="Choose stocks for your portfolio"
#     )
    
#     # Historical period
#     days = st.slider(
#         "Historical Period (days)",
#         min_value=30,
#         max_value=730,
#         value=365,
#         step=30,
#         help="Number of days of historical data to analyze"
#     )
    
#     # Parallelization method
#     parallel_method = st.selectbox(
#         "Parallelization Method",
#         ["multiprocessing", "openmp", "mpi"],
#         help="Choose HPC acceleration method"
#     )
    
#     # Simulation parameters
#     st.markdown("---")
#     st.subheader("🎲 Monte Carlo Settings")
    
#     num_simulations = st.number_input(
#         "Number of Simulations",
#         min_value=100,
#         max_value=100000,
#         value=1000,
#         step=100,
#         help="More simulations = more accurate but slower"
#     )
    
#     forecast_days = st.slider(
#         "Forecast Period (days)",
#         min_value=7,
#         max_value=90,
#         value=30,
#         step=7,
#         help="Number of days to forecast"
#     )
    
#     st.markdown("---")
    
#     # Run Analysis Button
#     if st.button("🚀 Run Analysis", type="primary", use_container_width=True):
#         st.session_state.analysis_run = True
#         st.rerun()

# # Main content
# if st.session_state.analysis_run:
#     with st.spinner("🔄 Running portfolio analysis..."):
#         progress_bar = st.progress(0)
#         status_text = st.empty()
        
#         try:
#             # Step 1: Load data
#             status_text.text("📥 Loading historical data...")
#             progress_bar.progress(25)
#             historical_data = loader.download_historical_data(selected_stocks, days=days)
            
#             # Step 2: Calculate features
#             status_text.text("🔢 Calculating technical indicators...")
#             progress_bar.progress(50)
#             features = calculator.calculate_features_parallel(historical_data)
            
#             # Step 3: Fetch real-time quotes
#             status_text.text("💰 Fetching real-time prices...")
#             progress_bar.progress(75)
#             realtime_quotes = fetcher.get_quotes_batch(selected_stocks)
            
#             # Step 4: Calculate risk
#             status_text.text("⚠️ Calculating portfolio risk...")
#             progress_bar.progress(90)
#             correlation = risk_calc.calculate_correlation_matrix(features)
#             volatility = risk_calc.calculate_volatility(features)
#             portfolio_risk = risk_calc.calculate_portfolio_risk(features)
            
#             progress_bar.progress(100)
#             status_text.text("✅ Analysis complete!")
            
#             # Store results
#             st.session_state.results = {
#                 'historical_data': historical_data,
#                 'features': features,
#                 'quotes': realtime_quotes,
#                 'correlation': correlation,
#                 'volatility': volatility,
#                 'portfolio_risk': portfolio_risk,
#                 'timestamp': datetime.now()
#             }
            
#             time.sleep(1)
#             progress_bar.empty()
#             status_text.empty()
            
#         except Exception as e:
#             st.error(f"❌ Analysis failed: {str(e)}")
#             st.stop()

# # Display results
# if st.session_state.results:
#     results = st.session_state.results
    
#     # Timestamp
#     st.markdown(f"*Last updated: {results['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}*")
    
#     # Real-time Prices
#     st.markdown("## 💰 Real-Time Prices")
    
#     cols = st.columns(len(selected_stocks))
#     for idx, stock in enumerate(selected_stocks):
#         with cols[idx]:
#             if results['quotes'].get(stock):
#                 q = results['quotes'][stock]
#                 price = q.get('price', 0) or 0
#                 change = q.get('change_percent', 0) or 0
                
#                 if price > 0:
#                     st.metric(
#                         label=stock,
#                         value=f"${price:.2f}",
#                         delta=f"{change:.2f}%"
#                     )
#                 else:
#                     st.metric(label=stock, value="N/A")
    
#     st.markdown("---")
    
#     # Risk Metrics
#     st.markdown("## ⚠️ Portfolio Risk Metrics")
    
#     col1, col2, col3, col4 = st.columns(4)
    
#     with col1:
#         st.metric(
#             "Expected Return (30d)",
#             f"{results['portfolio_risk']['mean_return']:.2f}%",
#             help="Average expected return over 30 days"
#         )
    
#     with col2:
#         st.metric(
#             "Volatility",
#             f"{results['portfolio_risk']['std_return']:.2f}%",
#             help="Standard deviation of returns"
#         )
    
#     with col3:
#         st.metric(
#             "Value at Risk (95%)",
#             f"{results['portfolio_risk']['var_95']:.2f}",
#             help="Maximum loss at 95% confidence"
#         )
    
#     with col4:
#         st.metric(
#             "Value at Risk (99%)",
#             f"{results['portfolio_risk']['var_99']:.2f}",
#             help="Maximum loss at 99% confidence"
#         )
    
#     st.markdown("---")
    
#     # Volatility Chart
#     st.markdown("## 📈 Volatility Analysis")
    
#     vol_df = pd.DataFrame({
#         'Stock': list(results['volatility'].keys()),
#         'Volatility (%)': list(results['volatility'].values())
#     })
    
#     fig_vol = px.bar(
#         vol_df,
#         x='Stock',
#         y='Volatility (%)',
#         title='Stock Volatility Comparison',
#         color='Volatility (%)',
#         color_continuous_scale='Reds'
#     )
#     fig_vol.update_layout(height=400)
#     st.plotly_chart(fig_vol, use_container_width=True)
    
#     # Correlation Heatmap
#     st.markdown("## 🔗 Correlation Matrix")
    
#     # Convert correlation dict to DataFrame
#     corr_stocks = list(results['correlation'].keys())
#     corr_matrix = [[results['correlation'][s1][s2] for s2 in corr_stocks] for s1 in corr_stocks]
    
#     fig_corr = go.Figure(data=go.Heatmap(
#         z=corr_matrix,
#         x=corr_stocks,
#         y=corr_stocks,
#         colorscale='RdBu',
#         zmid=0,
#         text=[[f"{val:.2f}" for val in row] for row in corr_matrix],
#         texttemplate="%{text}",
#         textfont={"size": 10},
#         colorbar=dict(title="Correlation")
#     ))
    
#     fig_corr.update_layout(
#         title='Stock Correlation Heatmap',
#         height=600,
#         xaxis_title="Stock",
#         yaxis_title="Stock"
#     )
    
#     st.plotly_chart(fig_corr, use_container_width=True)
    
#     # Download Report
#     st.markdown("---")
#     st.markdown("## 📥 Export Results")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         # Create CSV report
#         report_data = {
#             'Metric': ['Expected Return', 'Volatility', 'VaR (95%)', 'VaR (99%)', 'Expected Shortfall'],
#             'Value': [
#                 f"{results['portfolio_risk']['mean_return']:.2f}%",
#                 f"{results['portfolio_risk']['std_return']:.2f}%",
#                 f"{results['portfolio_risk']['var_95']:.2f}",
#                 f"{results['portfolio_risk']['var_99']:.2f}",
#                 f"{results['portfolio_risk']['expected_shortfall']:.2f}"
#             ]
#         }
#         report_df = pd.DataFrame(report_data)
        
#         csv = report_df.to_csv(index=False)
#         st.download_button(
#             label="📄 Download CSV Report",
#             data=csv,
#             file_name=f"portfolio_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
#             mime="text/csv",
#             use_container_width=True
#         )
    
#     with col2:
#         st.download_button(
#             label="📊 Download Volatility Data",
#             data=vol_df.to_csv(index=False),
#             file_name=f"volatility_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
#             mime="text/csv",
#             use_container_width=True
#         )

# else:
#     # Welcome screen
#     st.info("👈 Configure your analysis in the sidebar and click '🚀 Run Analysis' to get started!")
    
#     # Show example charts
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.markdown("### 📊 Features")
#         st.markdown("""
#         - **Real-time Stock Prices** from Finnhub API
#         - **Technical Indicators** (RSI, MACD, Moving Averages)
#         - **Monte Carlo Simulations** with HPC acceleration
#         - **Risk Metrics** (VaR, Expected Shortfall)
#         - **Correlation Analysis**
#         - **Interactive Visualizations**
#         """)
    
#     with col2:
#         st.markdown("### ⚡ HPC Methods")
#         st.markdown("""
#         - **Multiprocessing**: Python parallel processing
#         - **OpenMP**: CPU multi-threading (Numba)
#         - **MPI**: Distributed computing
#         - **GPU**: CUDA acceleration (if available)
#         """)

# # Footer
# st.markdown("---")
# st.markdown(
#     '<div style="text-align: center; color: #888;">Built with Streamlit • Powered by HPC</div>',
#     unsafe_allow_html=True
# )





# import streamlit as st
# import sys
# from pathlib import Path
# import pandas as pd
# import plotly.graph_objects as go
# import plotly.express as px
# from datetime import datetime
# import time

# # Add project root to path
# sys.path.insert(0, str(Path(__file__).parent.parent))

# from src.data.data_loader import loader
# from src.data.data_fetcher import fetcher
# from src.features.feature_calculator import calculator
# from src.risk.risk_calculator import risk_calc
# from config.config import config

# # Page configuration
# st.set_page_config(
#     page_title="Portfolio Risk Analyzer",
#     page_icon="📊",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Enhanced Custom CSS
# st.markdown("""
# <style>
#     /* Fix white background in metrics */
#     [data-testid="stMetricValue"] {
#         color: #ffffff !important;
#         font-size: 28px !important;
#         font-weight: 600 !important;
#     }
    
#     [data-testid="stMetricLabel"] {
#         color: #aaaaaa !important;
#         font-size: 14px !important;
#     }
    
#     [data-testid="stMetricDelta"] {
#         font-size: 16px !important;
#     }
    
#     /* Make metric containers visible */
#     [data-testid="stMetric"] {
#         background-color: #1e1e1e !important;
#         padding: 1.5rem !important;
#         border-radius: 12px !important;
#         border: 1px solid #333 !important;
#         box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1) !important;
#     }
    
#     /* Header styling */
#     .main-header {
#         font-size: 3rem;
#         font-weight: bold;
#         text-align: center;
#         background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         margin-bottom: 2rem;
#     }
    
#     /* Button styling */
#     .stButton > button {
#         width: 100%;
#         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#         color: white;
#         border: none;
#         padding: 0.75rem 1.5rem;
#         border-radius: 8px;
#         font-weight: 600;
#         font-size: 16px;
#     }
    
#     .stButton > button:hover {
#         background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
#         transform: translateY(-2px);
#         box-shadow: 0 6px 12px rgba(102, 126, 234, 0.4);
#     }
    
#     /* Sidebar styling */
#     [data-testid="stSidebar"] {
#         background-color: #1a1a1a;
#     }
    
#     /* Download button styling */
#     .stDownloadButton > button {
#         width: 100%;
#         background-color: #10b981;
#         color: white;
#         border-radius: 8px;
#         padding: 0.75rem;
#         font-weight: 600;
#     }
# </style>
# """, unsafe_allow_html=True)

# # Initialize session state
# if 'analysis_run' not in st.session_state:
#     st.session_state.analysis_run = False
# if 'results' not in st.session_state:
#     st.session_state.results = {}

# # Header
# st.markdown('<h1 class="main-header">📊 Portfolio Risk Analyzer</h1>', unsafe_allow_html=True)
# st.markdown("### AI-Powered Portfolio Risk Analysis with HPC")

# # Sidebar
# with st.sidebar:
#     st.image("https://via.placeholder.com/150x50/667eea/ffffff?text=HPC+Finance", use_column_width=True)
#     st.markdown("---")
    
#     st.subheader("⚙️ Configuration")
    
#     # Stock selection
#     all_stocks = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "TCS", "SBI", "NVDA", "HDFC"]
#     selected_stocks = st.multiselect(
#         "Select Stocks",
#         all_stocks,
#         default=config.stocks[:5],
#         help="Choose stocks for your portfolio"
#     )
    
#     # Historical period
#     days = st.slider(
#         "Historical Period (days)",
#         min_value=30,
#         max_value=730,
#         value=365,
#         step=30,
#         help="Number of days of historical data to analyze"
#     )
    
#     # Parallelization method
#     parallel_method = st.selectbox(
#         "Parallelization Method",
#         ["multiprocessing", "openmp", "mpi"],
#         help="Choose HPC acceleration method"
#     )
    
#     # Simulation parameters
#     st.markdown("---")
#     st.subheader("🎲 Monte Carlo Settings")
    
#     num_simulations = st.number_input(
#         "Number of Simulations",
#         min_value=100,
#         max_value=100000,
#         value=1000,
#         step=100,
#         help="More simulations = more accurate but slower"
#     )
    
#     forecast_days = st.slider(
#         "Forecast Period (days)",
#         min_value=7,
#         max_value=90,
#         value=30,
#         step=7,
#         help="Number of days to forecast"
#     )
    
#     st.markdown("---")
    
#     # Run Analysis Button
#     if st.button("🚀 Run Analysis", type="primary", use_container_width=True):
#         st.session_state.analysis_run = True
#         st.rerun()

# # Main content
# if st.session_state.analysis_run:
#     with st.spinner("🔄 Running portfolio analysis..."):
#         progress_bar = st.progress(0)
#         status_text = st.empty()
        
#         try:
#             # Step 1: Load data
#             status_text.text("📥 Loading historical data...")
#             progress_bar.progress(25)
#             historical_data = loader.download_historical_data(selected_stocks, days=days)
            
#             # Step 2: Calculate features
#             status_text.text("🔢 Calculating technical indicators...")
#             progress_bar.progress(50)
#             features = calculator.calculate_features_parallel(historical_data)
            
#             # Step 3: Fetch real-time quotes
#             status_text.text("💰 Fetching real-time prices...")
#             progress_bar.progress(75)
#             realtime_quotes = fetcher.get_quotes_batch(selected_stocks)
            
#             # Step 4: Calculate risk
#             status_text.text("⚠️ Calculating portfolio risk...")
#             progress_bar.progress(90)
#             correlation = risk_calc.calculate_correlation_matrix(features)
#             volatility = risk_calc.calculate_volatility(features)
#             portfolio_risk = risk_calc.calculate_portfolio_risk(features)
            
#             progress_bar.progress(100)
#             status_text.text("✅ Analysis complete!")
            
#             # Store results
#             st.session_state.results = {
#                 'historical_data': historical_data,
#                 'features': features,
#                 'quotes': realtime_quotes,
#                 'correlation': correlation,
#                 'volatility': volatility,
#                 'portfolio_risk': portfolio_risk,
#                 'timestamp': datetime.now()
#             }
            
#             time.sleep(1)
#             progress_bar.empty()
#             status_text.empty()
            
#         except Exception as e:
#             st.error(f"❌ Analysis failed: {str(e)}")
#             st.stop()

# # Display results
# if st.session_state.results:
#     results = st.session_state.results
    
#     # Timestamp
#     st.markdown(f"*Last updated: {results['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}*")
#     st.markdown("---")
    
#     # Real-time Prices Section
#     st.markdown("## 💰 Real-Time Prices")
    
#     # Show prices in a nice table format as fallback
#     price_data = []
#     for stock in selected_stocks:
#         if results['quotes'].get(stock):
#             q = results['quotes'][stock]
#             price = q.get('price', 0) or 0
#             change = q.get('change_percent', 0) or 0
#             source = q.get('source', 'Finnhub')
            
#             if price > 0:
#                 price_data.append({
#                     'Stock': stock,
#                     'Price': f"${price:.2f}",
#                     'Change': f"{change:+.2f}%",
#                     'Source': '📊 CSV' if source == 'csv' else '🟢 Live'
#                 })
#             else:
#                 price_data.append({
#                     'Stock': stock,
#                     'Price': 'N/A',
#                     'Change': 'N/A',
#                     'Source': '⚪ N/A'
#                 })
    
#     # Display as metrics in columns
#     cols = st.columns(min(5, len(price_data)))
#     for idx, data in enumerate(price_data):
#         with cols[idx % len(cols)]:
#             change_str = data['Change'].replace('+', '').replace('%', '')
#             try:
#                 change_val = float(change_str)
#                 delta_color = "normal"
#             except:
#                 change_val = None
#                 delta_color = "off"
            
#             st.metric(
#                 label=f"{data['Stock']} {data['Source']}",
#                 value=data['Price'],
#                 delta=data['Change'] if change_val is not None else None,
#                 delta_color=delta_color
#             )
    
#     st.markdown("---")
    
#     # Risk Metrics Section
#     st.markdown("## ⚠️ Portfolio Risk Metrics")
    
#     risk = results['portfolio_risk']
    
#     col1, col2, col3, col4 = st.columns(4)
    
#     with col1:
#         st.metric(
#             "📈 Expected Return",
#             f"{risk.get('mean_return', 0):.2f}%",
#             help="Average expected return over forecast period"
#         )
    
#     with col2:
#         st.metric(
#             "📊 Volatility",
#             f"{risk.get('std_return', 0):.2f}%",
#             help="Standard deviation of returns"
#         )
    
#     with col3:
#         st.metric(
#             "⚠️ VaR (95%)",
#             f"{risk.get('var_95', 0):.2f}%",
#             delta="Worst 5% scenario",
#             delta_color="inverse",
#             help="Maximum loss at 95% confidence"
#         )
    
#     with col4:
#         st.metric(
#             "🔴 VaR (99%)",
#             f"{risk.get('var_99', 0):.2f}%",
#             delta="Worst 1% scenario",
#             delta_color="inverse",
#             help="Maximum loss at 99% confidence"
#         )
    
#     # Additional Risk Metrics
#     col1, col2, col3, col4 = st.columns(4)
    
#     with col1:
#         st.metric(
#             "💥 Expected Shortfall",
#             f"{risk.get('expected_shortfall', 0):.2f}%",
#             help="Average loss in worst 5% of scenarios"
#         )
    
#     with col2:
#         st.metric(
#             "📉 Min Return",
#             f"{risk.get('min_return', 0):.2f}%",
#             help="Worst case scenario"
#         )
    
#     with col3:
#         st.metric(
#             "📈 Max Return",
#             f"{risk.get('max_return', 0):.2f}%",
#             help="Best case scenario"
#         )
    
#     with col4:
#         st.info(f"📅 Forecast: {forecast_days} days")
    
#     st.markdown("---")
    
#     # Volatility Chart
#     st.markdown("## 📈 Volatility Analysis")
    
#     vol_df = pd.DataFrame({
#         'Stock': list(results['volatility'].keys()),
#         'Volatility (%)': list(results['volatility'].values())
#     })
    
#     fig_vol = px.bar(
#         vol_df,
#         x='Stock',
#         y='Volatility (%)',
#         title='Stock Volatility Comparison',
#         color='Volatility (%)',
#         color_continuous_scale='Reds'
#     )
#     fig_vol.update_layout(height=400)
#     st.plotly_chart(fig_vol, use_container_width=True)
    
#     # Correlation Heatmap
#     st.markdown("## 🔗 Correlation Matrix")
    
#     # Convert correlation dict to DataFrame
#     corr_stocks = list(results['correlation'].keys())
#     corr_matrix = [[results['correlation'][s1][s2] for s2 in corr_stocks] for s1 in corr_stocks]
    
#     fig_corr = go.Figure(data=go.Heatmap(
#         z=corr_matrix,
#         x=corr_stocks,
#         y=corr_stocks,
#         colorscale='RdBu',
#         zmid=0,
#         text=[[f"{val:.2f}" for val in row] for row in corr_matrix],
#         texttemplate="%{text}",
#         textfont={"size": 10},
#         colorbar=dict(title="Correlation")
#     ))
    
#     fig_corr.update_layout(
#         title='Stock Correlation Heatmap',
#         height=600,
#         xaxis_title="Stock",
#         yaxis_title="Stock"
#     )
    
#     st.plotly_chart(fig_corr, use_container_width=True)
    
#     # Download Report
#     st.markdown("---")
#     st.markdown("## 📥 Export Results")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         # Create CSV report
#         report_data = {
#             'Metric': ['Expected Return', 'Volatility', 'VaR (95%)', 'VaR (99%)', 'Expected Shortfall'],
#             'Value': [
#                 f"{risk.get('mean_return', 0):.2f}%",
#                 f"{risk.get('std_return', 0):.2f}%",
#                 f"{risk.get('var_95', 0):.2f}%",
#                 f"{risk.get('var_99', 0):.2f}%",
#                 f"{risk.get('expected_shortfall', 0):.2f}%"
#             ]
#         }
#         report_df = pd.DataFrame(report_data)
        
#         csv = report_df.to_csv(index=False)
#         st.download_button(
#             label="📄 Download CSV Report",
#             data=csv,
#             file_name=f"portfolio_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
#             mime="text/csv",
#             use_container_width=True
#         )
    
#     with col2:
#         st.download_button(
#             label="📊 Download Volatility Data",
#             data=vol_df.to_csv(index=False),
#             file_name=f"volatility_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
#             mime="text/csv",
#             use_container_width=True
#         )

# else:
#     # Welcome screen
#     st.info("👈 Configure your analysis in the sidebar and click '🚀 Run Analysis' to get started!")
    
#     # Show example charts
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.markdown("### 📊 Features")
#         st.markdown("""
#         - **Real-time Stock Prices** from Finnhub API
#         - **Technical Indicators** (RSI, MACD, Moving Averages)
#         - **Monte Carlo Simulations** with HPC acceleration
#         - **Risk Metrics** (VaR, Expected Shortfall)
#         - **Correlation Analysis**
#         - **Interactive Visualizations**
#         """)
    
#     with col2:
#         st.markdown("### ⚡ HPC Methods")
#         st.markdown("""
#         - **Multiprocessing**: Python parallel processing
#         - **OpenMP**: CPU multi-threading (Numba)
#         - **MPI**: Distributed computing
#         - **GPU**: CUDA acceleration (if available)
#         """)

# # Footer
# st.markdown("---")
# st.markdown(
#     '<div style="text-align: center; color: #888;">Built with Streamlit • Powered by HPC</div>',
#     unsafe_allow_html=True
# )









# import streamlit as st
# import sys
# from pathlib import Path
# import pandas as pd
# import plotly.graph_objects as go
# import plotly.express as px
# from datetime import datetime
# import time

# # Add project root to path
# sys.path.insert(0, str(Path(__file__).parent.parent))

# from src.data.data_loader import loader
# from src.data.data_fetcher import fetcher
# from src.features.feature_calculator import calculator
# from src.risk.risk_calculator import risk_calc
# from config.config import config

# # Page configuration
# st.set_page_config(
#     page_title="Portfolio Risk Analyzer",
#     page_icon="📊",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Enhanced Custom CSS
# st.markdown("""
# <style>
#     /* Fix white background in metrics */
#     [data-testid="stMetricValue"] {
#         color: #ffffff !important;
#         font-size: 28px !important;
#         font-weight: 600 !important;
#     }
    
#     [data-testid="stMetricLabel"] {
#         color: #aaaaaa !important;
#         font-size: 14px !important;
#     }
    
#     [data-testid="stMetricDelta"] {
#         font-size: 16px !important;
#     }
    
#     /* Make metric containers visible */
#     [data-testid="stMetric"] {
#         background-color: #1e1e1e !important;
#         padding: 1.5rem !important;
#         border-radius: 12px !important;
#         border: 1px solid #333 !important;
#         box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1) !important;
#     }
    
#     /* Header styling */
#     .main-header {
#         font-size: 3rem;
#         font-weight: bold;
#         text-align: center;
#         background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         margin-bottom: 2rem;
#     }
    
#     /* Button styling */
#     .stButton > button {
#         width: 100%;
#         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#         color: white;
#         border: none;
#         padding: 0.75rem 1.5rem;
#         border-radius: 8px;
#         font-weight: 600;
#         font-size: 16px;
#     }
    
#     .stButton > button:hover {
#         background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
#         transform: translateY(-2px);
#         box-shadow: 0 6px 12px rgba(102, 126, 234, 0.4);
#     }
    
#     /* Sidebar styling */
#     [data-testid="stSidebar"] {
#         background-color: #1a1a1a;
#     }
    
#     /* Download button styling */
#     .stDownloadButton > button {
#         width: 100%;
#         background-color: #10b981;
#         color: white;
#         border-radius: 8px;
#         padding: 0.75rem;
#         font-weight: 600;
#     }
# </style>
# """, unsafe_allow_html=True)

# # Initialize session state
# if 'analysis_run' not in st.session_state:
#     st.session_state.analysis_run = False
# if 'results' not in st.session_state:
#     st.session_state.results = {}

# # Header
# st.markdown('<h1 class="main-header">📊 Portfolio Risk Analyzer</h1>', unsafe_allow_html=True)
# st.markdown("### AI-Powered Portfolio Risk Analysis with HPC")

# # Sidebar
# with st.sidebar:
#     st.image("https://via.placeholder.com/150x50/667eea/ffffff?text=HPC+Finance", use_column_width=True)
#     st.markdown("---")
    
#     st.subheader("⚙️ Configuration")
    
#     # Stock selection
#     all_stocks = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "TCS", "SBI", "NVDA", "HDFC"]
#     selected_stocks = st.multiselect(
#         "Select Stocks",
#         all_stocks,
#         default=config.stocks[:5],
#         help="Choose stocks for your portfolio"
#     )
    
#     # Historical period
#     days = st.slider(
#         "Historical Period (days)",
#         min_value=30,
#         max_value=730,
#         value=365,
#         step=30,
#         help="Number of days of historical data to analyze"
#     )
    
#     # Parallelization method
#     parallel_method = st.selectbox(
#         "Parallelization Method",
#         ["multiprocessing", "openmp", "mpi"],
#         help="Choose HPC acceleration method"
#     )
    
#     # Simulation parameters
#     st.markdown("---")
#     st.subheader("🎲 Monte Carlo Settings")
    
#     num_simulations = st.number_input(
#         "Number of Simulations",
#         min_value=100,
#         max_value=100000,
#         value=1000,
#         step=100,
#         help="More simulations = more accurate but slower"
#     )
    
#     forecast_days = st.slider(
#         "Forecast Period (days)",
#         min_value=7,
#         max_value=90,
#         value=30,
#         step=7,
#         help="Number of days to forecast"
#     )
    
#     st.markdown("---")
    
#     # Run Analysis Button
#     if st.button("🚀 Run Analysis", type="primary", use_container_width=True):
#         st.session_state.analysis_run = True
#         st.rerun()

# # Main content
# if st.session_state.analysis_run:
#     with st.spinner("🔄 Running portfolio analysis..."):
#         progress_bar = st.progress(0)
#         status_text = st.empty()
        
#         try:
#             # Step 1: Load data
#             status_text.text("📥 Loading historical data...")
#             progress_bar.progress(25)
#             historical_data = loader.download_historical_data(selected_stocks, days=days)
            
#             # Step 2: Calculate features
#             status_text.text("🔢 Calculating technical indicators...")
#             progress_bar.progress(50)
#             features = calculator.calculate_features_parallel(historical_data)
            
#             # Step 3: Fetch real-time quotes
#             status_text.text("💰 Fetching real-time prices...")
#             progress_bar.progress(75)
#             realtime_quotes = fetcher.get_quotes_batch(selected_stocks)
            
#             # Step 4: Calculate risk
#             status_text.text("⚠️ Calculating portfolio risk...")
#             progress_bar.progress(90)
#             correlation = risk_calc.calculate_correlation_matrix(features)
#             volatility = risk_calc.calculate_volatility(features)
#             portfolio_risk = risk_calc.calculate_portfolio_risk(features, forecast_days=forecast_days)
            
#             progress_bar.progress(100)
#             status_text.text("✅ Analysis complete!")
            
#             # Store results
#             st.session_state.results = {
#                 'historical_data': historical_data,
#                 'features': features,
#                 'quotes': realtime_quotes,
#                 'correlation': correlation,
#                 'volatility': volatility,
#                 'portfolio_risk': portfolio_risk,
#                 'timestamp': datetime.now()
#             }
            
#             time.sleep(1)
#             progress_bar.empty()
#             status_text.empty()
            
#         except Exception as e:
#             st.error(f"❌ Analysis failed: {str(e)}")
#             st.stop()

# # Display results
# if st.session_state.results:
#     results = st.session_state.results
    
#     # Timestamp
#     st.markdown(f"*Last updated: {results['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}*")
#     st.markdown("---")
    
#     # Real-time Prices Section
#     st.markdown("## 💰 Real-Time Prices")
    
#     # Show prices in a nice table format as fallback
#     price_data = []
#     for stock in selected_stocks:
#         if results['quotes'].get(stock):
#             q = results['quotes'][stock]
#             price = q.get('price', 0) or 0
#             change = q.get('change_percent', 0) or 0
#             source = q.get('source', 'Finnhub')
            
#             if price > 0:
#                 price_data.append({
#                     'Stock': stock,
#                     'Price': f"${price:.2f}",
#                     'Change': f"{change:+.2f}%",
#                     'Source': '📊 CSV' if source == 'csv' else '🟢 Live'
#                 })
#             else:
#                 price_data.append({
#                     'Stock': stock,
#                     'Price': 'N/A',
#                     'Change': 'N/A',
#                     'Source': '⚪ N/A'
#                 })
    
#     # Display as metrics in columns
#     cols = st.columns(min(5, len(price_data)))
#     for idx, data in enumerate(price_data):
#         with cols[idx % len(cols)]:
#             change_str = data['Change'].replace('+', '').replace('%', '')
#             try:
#                 change_val = float(change_str)
#                 delta_color = "normal"
#             except:
#                 change_val = None
#                 delta_color = "off"
            
#             st.metric(
#                 label=f"{data['Stock']} {data['Source']}",
#                 value=data['Price'],
#                 delta=data['Change'] if change_val is not None else None,
#                 delta_color=delta_color
#             )
    
#     st.markdown("---")
    
#     # Risk Metrics Section
#     st.markdown("## ⚠️ Portfolio Risk Metrics")
    
#     risk = results['portfolio_risk']
    
#     col1, col2, col3, col4 = st.columns(4)
    
#     with col1:
#         st.metric(
#             "📈 Expected Return",
#             f"{risk.get('mean_return', 0):.2f}%",
#             help="Average expected return over forecast period"
#         )
    
#     with col2:
#         st.metric(
#             "📊 Volatility",
#             f"{risk.get('std_return', 0):.2f}%",
#             help="Standard deviation of returns"
#         )
    
#     with col3:
#         st.metric(
#             "⚠️ VaR (95%)",
#             f"{risk.get('var_95', 0):.2f}%",
#             delta="Worst 5% scenario",
#             delta_color="inverse",
#             help="Maximum loss at 95% confidence"
#         )
    
#     with col4:
#         st.metric(
#             "🔴 VaR (99%)",
#             f"{risk.get('var_99', 0):.2f}%",
#             delta="Worst 1% scenario",
#             delta_color="inverse",
#             help="Maximum loss at 99% confidence"
#         )
    
#     # Additional Risk Metrics
#     col1, col2, col3, col4 = st.columns(4)
    
#     with col1:
#         st.metric(
#             "💥 Expected Shortfall",
#             f"{risk.get('expected_shortfall', 0):.2f}%",
#             help="Average loss in worst 5% of scenarios"
#         )
    
#     with col2:
#         st.metric(
#             "📉 Min Return",
#             f"{risk.get('min_return', 0):.2f}%",
#             help="Worst case scenario"
#         )
    
#     with col3:
#         st.metric(
#             "📈 Max Return",
#             f"{risk.get('max_return', 0):.2f}%",
#             help="Best case scenario"
#         )
    
#     with col4:
#         st.info(f"📅 Forecast: {forecast_days} days")
    
#     st.markdown("---")
    
#     # Volatility Chart
#     st.markdown("## 📈 Volatility Analysis")
    
#     vol_df = pd.DataFrame({
#         'Stock': list(results['volatility'].keys()),
#         'Volatility (%)': list(results['volatility'].values())
#     })
    
#     fig_vol = px.bar(
#         vol_df,
#         x='Stock',
#         y='Volatility (%)',
#         title='Stock Volatility Comparison',
#         color='Volatility (%)',
#         color_continuous_scale='Reds'
#     )
#     fig_vol.update_layout(height=400)
#     st.plotly_chart(fig_vol, use_container_width=True)
    
#     # Correlation Heatmap
#     st.markdown("## 🔗 Correlation Matrix")
    
#     # Convert correlation dict to DataFrame
#     corr_stocks = list(results['correlation'].keys())
#     corr_matrix = [[results['correlation'][s1][s2] for s2 in corr_stocks] for s1 in corr_stocks]
    
#     fig_corr = go.Figure(data=go.Heatmap(
#         z=corr_matrix,
#         x=corr_stocks,
#         y=corr_stocks,
#         colorscale='RdBu',
#         zmid=0,
#         text=[[f"{val:.2f}" for val in row] for row in corr_matrix],
#         texttemplate="%{text}",
#         textfont={"size": 10},
#         colorbar=dict(title="Correlation")
#     ))
    
#     fig_corr.update_layout(
#         title='Stock Correlation Heatmap',
#         height=600,
#         xaxis_title="Stock",
#         yaxis_title="Stock"
#     )
    
#     st.plotly_chart(fig_corr, use_container_width=True)
    
#     # Download Report
#     st.markdown("---")
#     st.markdown("## 📥 Export Results")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         # Create CSV report
#         report_data = {
#             'Metric': ['Expected Return', 'Volatility', 'VaR (95%)', 'VaR (99%)', 'Expected Shortfall'],
#             'Value': [
#                 f"{risk.get('mean_return', 0):.2f}%",
#                 f"{risk.get('std_return', 0):.2f}%",
#                 f"{risk.get('var_95', 0):.2f}%",
#                 f"{risk.get('var_99', 0):.2f}%",
#                 f"{risk.get('expected_shortfall', 0):.2f}%"
#             ]
#         }
#         report_df = pd.DataFrame(report_data)
        
#         csv = report_df.to_csv(index=False)
#         st.download_button(
#             label="📄 Download CSV Report",
#             data=csv,
#             file_name=f"portfolio_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
#             mime="text/csv",
#             use_container_width=True
#         )
    
#     with col2:
#         st.download_button(
#             label="📊 Download Volatility Data",
#             data=vol_df.to_csv(index=False),
#             file_name=f"volatility_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
#             mime="text/csv",
#             use_container_width=True
#         )

# else:
#     # Welcome screen
#     st.info("👈 Configure your analysis in the sidebar and click '🚀 Run Analysis' to get started!")
    
#     # Show example charts
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.markdown("### 📊 Features")
#         st.markdown("""
#         - **Real-time Stock Prices** from Finnhub API
#         - **Technical Indicators** (RSI, MACD, Moving Averages)
#         - **Monte Carlo Simulations** with HPC acceleration
#         - **Risk Metrics** (VaR, Expected Shortfall)
#         - **Correlation Analysis**
#         - **Interactive Visualizations**
#         """)
    
#     with col2:
#         st.markdown("### ⚡ HPC Methods")
#         st.markdown("""
#         - **Multiprocessing**: Python parallel processing
#         - **OpenMP**: CPU multi-threading (Numba)
#         - **MPI**: Distributed computing
#         - **GPU**: CUDA acceleration (if available)
#         """)

# # Footer
# st.markdown("---")
# st.markdown(
#     '<div style="text-align: center; color: #888;">Built with Streamlit • Powered by HPC</div>',
#     unsafe_allow_html=True
# )













# import streamlit as st
# import sys
# from pathlib import Path
# import pandas as pd
# import plotly.graph_objects as go
# import plotly.express as px
# from datetime import datetime
# import time

# # Add project root to path
# sys.path.insert(0, str(Path(__file__).parent.parent))

# from src.data.data_loader import loader
# from src.data.data_fetcher import fetcher
# from src.features.feature_calculator import calculator
# from src.risk.risk_calculator import risk_calc
# from src.utils.performance_tracker import tracker
# from config.config import config

# # Page configuration
# st.set_page_config(
#     page_title="Portfolio Risk Analyzer",
#     page_icon="📊",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Enhanced Custom CSS
# st.markdown("""
# <style>
#     /* Fix white background in metrics */
#     [data-testid="stMetricValue"] {
#         color: #ffffff !important;
#         font-size: 28px !important;
#         font-weight: 600 !important;
#     }
    
#     [data-testid="stMetricLabel"] {
#         color: #aaaaaa !important;
#         font-size: 14px !important;
#     }
    
#     [data-testid="stMetricDelta"] {
#         font-size: 16px !important;
#     }
    
#     /* Make metric containers visible */
#     [data-testid="stMetric"] {
#         background-color: #1e1e1e !important;
#         padding: 1.5rem !important;
#         border-radius: 12px !important;
#         border: 1px solid #333 !important;
#         box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1) !important;
#     }
    
#     /* Header styling */
#     .main-header {
#         font-size: 3rem;
#         font-weight: bold;
#         text-align: center;
#         background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         margin-bottom: 2rem;
#     }
    
#     /* Button styling */
#     .stButton > button {
#         width: 100%;
#         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#         color: white;
#         border: none;
#         padding: 0.75rem 1.5rem;
#         border-radius: 8px;
#         font-weight: 600;
#         font-size: 16px;
#     }
    
#     .stButton > button:hover {
#         background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
#         transform: translateY(-2px);
#         box-shadow: 0 6px 12px rgba(102, 126, 234, 0.4);
#     }
    
#     /* Sidebar styling */
#     [data-testid="stSidebar"] {
#         background-color: #1a1a1a;
#     }
    
#     /* Download button styling */
#     .stDownloadButton > button {
#         width: 100%;
#         background-color: #10b981;
#         color: white;
#         border-radius: 8px;
#         padding: 0.75rem;
#         font-weight: 600;
#     }
# </style>
# """, unsafe_allow_html=True)

# # Initialize session state
# if 'analysis_run' not in st.session_state:
#     st.session_state.analysis_run = False
# if 'results' not in st.session_state:
#     st.session_state.results = {}

# # Header
# st.markdown('<h1 class="main-header">📊 Portfolio Risk Analyzer</h1>', unsafe_allow_html=True)
# st.markdown("### AI-Powered Portfolio Risk Analysis with HPC")

# # Sidebar
# with st.sidebar:
#     st.image("https://via.placeholder.com/150x50/667eea/ffffff?text=HPC+Finance", use_column_width=True)
#     st.markdown("---")
    
#     st.subheader("⚙️ Configuration")
    
#     # Stock selection
#     all_stocks = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "TCS", "SBI", "NVDA", "HDFC"]
#     selected_stocks = st.multiselect(
#         "Select Stocks",
#         all_stocks,
#         default=config.stocks[:5],
#         help="Choose stocks for your portfolio"
#     )
    
#     # Historical period
#     days = st.slider(
#         "Historical Period (days)",
#         min_value=30,
#         max_value=730,
#         value=365,
#         step=30,
#         help="Number of days of historical data to analyze"
#     )
    
#     # Parallelization method
#     parallel_method = st.selectbox(
#         "Parallelization Method",
#         ["multiprocessing", "openmp", "mpi"],
#         help="Choose HPC acceleration method"
#     )
    
#     # Simulation parameters
#     st.markdown("---")
#     st.subheader("🎲 Monte Carlo Settings")
    
#     num_simulations = st.number_input(
#         "Number of Simulations",
#         min_value=100,
#         max_value=100000,
#         value=1000,
#         step=100,
#         help="More simulations = more accurate but slower"
#     )
    
#     forecast_days = st.slider(
#         "Forecast Period (days)",
#         min_value=7,
#         max_value=90,
#         value=30,
#         step=7,
#         help="Number of days to forecast"
#     )
    
#     st.markdown("---")
    
#     # Run Analysis Button
#     if st.button("🚀 Run Analysis", type="primary", use_container_width=True):
#         st.session_state.analysis_run = True
#         st.rerun()

# # Main content
# if st.session_state.analysis_run:
#     with st.spinner("🔄 Running portfolio analysis..."):
#         progress_bar = st.progress(0)
#         status_text = st.empty()
        
#         try:
#             # Start performance tracking
#             tracker.start_tracking()
            
#             # Step 1: Load data
#             status_text.text("📥 Loading historical data...")
#             progress_bar.progress(25)
#             historical_data = loader.download_historical_data(selected_stocks, days=days)
            
#             # Step 2: Calculate features
#             status_text.text("🔢 Calculating technical indicators...")
#             progress_bar.progress(50)
#             features = calculator.calculate_features_parallel(historical_data)
            
#             # Step 3: Fetch real-time quotes
#             status_text.text("💰 Fetching real-time prices...")
#             progress_bar.progress(75)
#             realtime_quotes = fetcher.get_quotes_batch(selected_stocks)
            
#             # Step 4: Calculate risk
#             status_text.text("⚠️ Calculating portfolio risk...")
#             progress_bar.progress(90)
#             correlation = risk_calc.calculate_correlation_matrix(features)
#             volatility = risk_calc.calculate_volatility(features)
#             portfolio_risk = risk_calc.calculate_portfolio_risk(features, forecast_days=forecast_days)
            
#             # Stop performance tracking
#             perf_metrics = tracker.stop_tracking(
#                 method=parallel_method,
#                 num_simulations=num_simulations,
#                 forecast_days=forecast_days,
#                 num_stocks=len(selected_stocks),
#                 historical_days=days
#             )
            
#             progress_bar.progress(100)
#             status_text.text("✅ Analysis complete!")
            
#             # Store results
#             st.session_state.results = {
#                 'historical_data': historical_data,
#                 'features': features,
#                 'quotes': realtime_quotes,
#                 'correlation': correlation,
#                 'volatility': volatility,
#                 'portfolio_risk': portfolio_risk,
#                 'timestamp': datetime.now(),
#                 'performance_metrics': perf_metrics
#             }
            
#             time.sleep(1)
#             progress_bar.empty()
#             status_text.empty()
            
#         except Exception as e:
#             st.error(f"❌ Analysis failed: {str(e)}")
#             st.stop()

# # Display results
# if st.session_state.results:
#     results = st.session_state.results
    
#     # Timestamp
#     st.markdown(f"*Last updated: {results['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}*")
#     st.markdown("---")
    
#     # Real-time Prices Section
#     st.markdown("## 💰 Real-Time Prices")
    
#     # Show prices in a nice table format as fallback
#     price_data = []
#     for stock in selected_stocks:
#         if results['quotes'].get(stock):
#             q = results['quotes'][stock]
#             price = q.get('price', 0) or 0
#             change = q.get('change_percent', 0) or 0
#             source = q.get('source', 'Finnhub')
            
#             if price > 0:
#                 price_data.append({
#                     'Stock': stock,
#                     'Price': f"${price:.2f}",
#                     'Change': f"{change:+.2f}%",
#                     'Source': '📊 CSV' if source == 'csv' else '🟢 Live'
#                 })
#             else:
#                 price_data.append({
#                     'Stock': stock,
#                     'Price': 'N/A',
#                     'Change': 'N/A',
#                     'Source': '⚪ N/A'
#                 })
    
#     # Display as metrics in columns
#     cols = st.columns(min(5, len(price_data)))
#     for idx, data in enumerate(price_data):
#         with cols[idx % len(cols)]:
#             change_str = data['Change'].replace('+', '').replace('%', '')
#             try:
#                 change_val = float(change_str)
#                 delta_color = "normal"
#             except:
#                 change_val = None
#                 delta_color = "off"
            
#             st.metric(
#                 label=f"{data['Stock']} {data['Source']}",
#                 value=data['Price'],
#                 delta=data['Change'] if change_val is not None else None,
#                 delta_color=delta_color
#             )
    
#     st.markdown("---")
    
#     # Risk Metrics Section
#     st.markdown("## ⚠️ Portfolio Risk Metrics")
    
#     risk = results['portfolio_risk']
    
#     col1, col2, col3, col4 = st.columns(4)
    
#     with col1:
#         st.metric(
#             "📈 Expected Return",
#             f"{risk.get('mean_return', 0):.2f}%",
#             help="Average expected return over forecast period"
#         )
    
#     with col2:
#         st.metric(
#             "📊 Volatility",
#             f"{risk.get('std_return', 0):.2f}%",
#             help="Standard deviation of returns"
#         )
    
#     with col3:
#         st.metric(
#             "⚠️ VaR (95%)",
#             f"{risk.get('var_95', 0):.2f}%",
#             delta="Worst 5% scenario",
#             delta_color="inverse",
#             help="Maximum loss at 95% confidence"
#         )
    
#     with col4:
#         st.metric(
#             "🔴 VaR (99%)",
#             f"{risk.get('var_99', 0):.2f}%",
#             delta="Worst 1% scenario",
#             delta_color="inverse",
#             help="Maximum loss at 99% confidence"
#         )
    
#     # Additional Risk Metrics
#     col1, col2, col3, col4 = st.columns(4)
    
#     with col1:
#         st.metric(
#             "💥 Expected Shortfall",
#             f"{risk.get('expected_shortfall', 0):.2f}%",
#             help="Average loss in worst 5% of scenarios"
#         )
    
#     with col2:
#         st.metric(
#             "📉 Min Return",
#             f"{risk.get('min_return', 0):.2f}%",
#             help="Worst case scenario"
#         )
    
#     with col3:
#         st.metric(
#             "📈 Max Return",
#             f"{risk.get('max_return', 0):.2f}%",
#             help="Best case scenario"
#         )
    
#     with col4:
#         st.info(f"📅 Forecast: {forecast_days} days")
    
#     st.markdown("---")
    
#     # Volatility Chart
#     st.markdown("## 📈 Volatility Analysis")
    
#     vol_df = pd.DataFrame({
#         'Stock': list(results['volatility'].keys()),
#         'Volatility (%)': list(results['volatility'].values())
#     })
    
#     fig_vol = px.bar(
#         vol_df,
#         x='Stock',
#         y='Volatility (%)',
#         title='Stock Volatility Comparison',
#         color='Volatility (%)',
#         color_continuous_scale='Reds'
#     )
#     fig_vol.update_layout(height=400)
#     st.plotly_chart(fig_vol, use_container_width=True)
    
#     # Correlation Heatmap
#     st.markdown("## 🔗 Correlation Matrix")
    
#     # Convert correlation dict to DataFrame
#     corr_stocks = list(results['correlation'].keys())
#     corr_matrix = [[results['correlation'][s1][s2] for s2 in corr_stocks] for s1 in corr_stocks]
    
#     fig_corr = go.Figure(data=go.Heatmap(
#         z=corr_matrix,
#         x=corr_stocks,
#         y=corr_stocks,
#         colorscale='RdBu',
#         zmid=0,
#         text=[[f"{val:.2f}" for val in row] for row in corr_matrix],
#         texttemplate="%{text}",
#         textfont={"size": 10},
#         colorbar=dict(title="Correlation")
#     ))
    
#     fig_corr.update_layout(
#         title='Stock Correlation Heatmap',
#         height=600,
#         xaxis_title="Stock",
#         yaxis_title="Stock"
#     )
    
#     st.plotly_chart(fig_corr, use_container_width=True)
    
#     # Performance Metrics Dashboard
#     st.markdown("---")
#     st.markdown("## ⚡ Performance Analytics")
    
#     # Get performance metrics
#     perf_metrics = results.get('performance_metrics')
#     if perf_metrics:
#         col1, col2, col3, col4 = st.columns(4)
        
#         with col1:
#             st.metric(
#                 "⏱️ Execution Time",
#                 f"{perf_metrics.execution_time:.2f}s",
#                 help="Total time to run analysis"
#             )
        
#         with col2:
#             st.metric(
#                 "🚀 Throughput",
#                 f"{perf_metrics.throughput:.0f} sims/s",
#                 help="Simulations per second"
#             )
        
#         with col3:
#             st.metric(
#                 "💻 CPU Usage",
#                 f"{perf_metrics.cpu_usage:.1f}%",
#                 help="Average CPU utilization"
#             )
        
#         with col4:
#             st.metric(
#                 "🧠 Peak Memory",
#                 f"{perf_metrics.memory_peak:.1f}MB",
#                 help="Maximum memory used during execution"
#             )
        
#         st.markdown(f"**Method Used:** `{perf_metrics.method.upper()}`")
#         st.markdown(f"**Configuration:** {perf_metrics.num_simulations} simulations | {perf_metrics.num_stocks} stocks | {perf_metrics.historical_days} historical days")
    
#     st.markdown("---")
    
#     # Performance Comparison Table
#     if len(tracker.metrics_history) > 0:
#         st.markdown("## 📊 Method Comparison")
        
#         comparison_df = tracker.get_metrics_dataframe()
        
#         # Display full metrics table
#         st.markdown("### Detailed Metrics")
#         st.dataframe(
#             comparison_df[[
#                 'method', 'execution_time', 'throughput', 
#                 'cpu_usage', 'memory_peak', 'num_simulations'
#             ]].style.format({
#                 'execution_time': '{:.2f}s',
#                 'throughput': '{:.0f}',
#                 'cpu_usage': '{:.1f}%',
#                 'memory_peak': '{:.1f}MB'
#             }),
#             use_container_width=True
#         )
        
#         # Performance insights
#         st.markdown("### Performance Insights")
#         insights = tracker.get_performance_insights()
        
#         col1, col2, col3 = st.columns(3)
        
#         with col1:
#             st.success(f"**Fastest:** {insights['fastest_method'].upper()}\n{insights['fastest_time']}")
        
#         with col2:
#             st.info(f"**Best Throughput:** {insights['best_throughput'].upper()}\n{insights['highest_throughput']}")
        
#         with col3:
#             st.warning(f"**Lowest Memory:** {insights['lowest_memory'].upper()}\n{insights['lowest_memory_peak']}")
        
#         # Comparison charts
#         col1, col2 = st.columns(2)
        
#         with col1:
#             fig_time = px.bar(
#                 comparison_df,
#                 x='method',
#                 y='execution_time',
#                 title='Execution Time Comparison',
#                 color='execution_time',
#                 color_continuous_scale='Blues',
#                 labels={'execution_time': 'Time (seconds)', 'method': 'Method'}
#             )
#             fig_time.update_layout(height=400)
#             st.plotly_chart(fig_time, use_container_width=True)
        
#         with col2:
#             fig_memory = px.bar(
#                 comparison_df,
#                 x='method',
#                 y='memory_peak',
#                 title='Peak Memory Usage Comparison',
#                 color='memory_peak',
#                 color_continuous_scale='Reds',
#                 labels={'memory_peak': 'Memory (MB)', 'method': 'Method'}
#             )
#             fig_memory.update_layout(height=400)
#             st.plotly_chart(fig_memory, use_container_width=True)
        
#         # Download performance data
#         col1, col2 = st.columns(2)
        
#         with col1:
#             csv_data = comparison_df.to_csv(index=False)
#             st.download_button(
#                 label="📥 Download Performance CSV",
#                 data=csv_data,
#                 file_name=f"performance_metrics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
#                 mime="text/csv",
#                 use_container_width=True
#             )
        
#         with col2:
#             json_data = comparison_df.to_json(orient='records')
#             st.download_button(
#                 label="📥 Download Performance JSON",
#                 data=json_data,
#                 file_name=f"performance_metrics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
#                 mime="application/json",
#                 use_container_width=True
#             )
    
#     st.markdown("---")
#     st.markdown("---")
#     st.markdown("## 📥 Export Results")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         # Create CSV report
#         report_data = {
#             'Metric': ['Expected Return', 'Volatility', 'VaR (95%)', 'VaR (99%)', 'Expected Shortfall'],
#             'Value': [
#                 f"{risk.get('mean_return', 0):.2f}%",
#                 f"{risk.get('std_return', 0):.2f}%",
#                 f"{risk.get('var_95', 0):.2f}%",
#                 f"{risk.get('var_99', 0):.2f}%",
#                 f"{risk.get('expected_shortfall', 0):.2f}%"
#             ]
#         }
#         report_df = pd.DataFrame(report_data)
        
#         csv = report_df.to_csv(index=False)
#         st.download_button(
#             label="📄 Download CSV Report",
#             data=csv,
#             file_name=f"portfolio_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
#             mime="text/csv",
#             use_container_width=True
#         )
    
#     with col2:
#         st.download_button(
#             label="📊 Download Volatility Data",
#             data=vol_df.to_csv(index=False),
#             file_name=f"volatility_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
#             mime="text/csv",
#             use_container_width=True
#         )

# else:
#     # Welcome screen
#     st.info("👈 Configure your analysis in the sidebar and click '🚀 Run Analysis' to get started!")
    
#     # Show example charts
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.markdown("### 📊 Features")
#         st.markdown("""
#         - **Real-time Stock Prices** from Finnhub API
#         - **Technical Indicators** (RSI, MACD, Moving Averages)
#         - **Monte Carlo Simulations** with HPC acceleration
#         - **Risk Metrics** (VaR, Expected Shortfall)
#         - **Correlation Analysis**
#         - **Interactive Visualizations**
#         """)
    
#     with col2:
#         st.markdown("### ⚡ HPC Methods")
#         st.markdown("""
#         - **Multiprocessing**: Python parallel processing
#         - **OpenMP**: CPU multi-threading (Numba)
#         - **MPI**: Distributed computing
#         - **GPU**: CUDA acceleration (if available)
#         """)

# # Footer
# st.markdown("---")
# st.markdown(
#     '<div style="text-align: center; color: #888;">Built with Streamlit • Powered by HPC</div>',
#     unsafe_allow_html=True
# )











import streamlit as st
import sys
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import time

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data.data_loader import loader
from src.data.data_fetcher import fetcher
from src.features.feature_calculator import calculator
from src.risk.risk_calculator import risk_calc
from src.utils.performance_tracker import tracker
from config.config import config

# Page configuration
st.set_page_config(
    page_title="Portfolio Risk Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Custom CSS
st.markdown("""
<style>
    /* Fix white background in metrics */
    [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 28px !important;
        font-weight: 600 !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #aaaaaa !important;
        font-size: 14px !important;
    }
    
    [data-testid="stMetricDelta"] {
        font-size: 16px !important;
    }
    
    /* Make metric containers visible */
    [data-testid="stMetric"] {
        background-color: #1e1e1e !important;
        padding: 1.5rem !important;
        border-radius: 12px !important;
        border: 1px solid #333 !important;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1) !important;
    }
    
    /* Header styling */
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    
    /* Button styling */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 1.5rem;
        border-radius: 8px;
        font-weight: 600;
        font-size: 16px;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(102, 126, 234, 0.4);
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #1a1a1a;
    }
    
    /* Download button styling */
    .stDownloadButton > button {
        width: 100%;
        background-color: #10b981;
        color: white;
        border-radius: 8px;
        padding: 0.75rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'analysis_run' not in st.session_state:
    st.session_state.analysis_run = False
if 'results' not in st.session_state:
    st.session_state.results = {}

# Header
st.markdown('<h1 class="main-header">📊 Portfolio Risk Analyzer</h1>', unsafe_allow_html=True)
st.markdown("### AI-Powered Portfolio Risk Analysis with HPC")

# Sidebar
with st.sidebar:
    st.image("https://via.placeholder.com/150x50/667eea/ffffff?text=HPC+Finance", use_column_width=True)
    st.markdown("---")
    
    st.subheader("⚙️ Configuration")
    
    # Stock selection
    all_stocks = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "TCS", "SBI", "NVDA", "HDFC"]
    selected_stocks = st.multiselect(
        "Select Stocks",
        all_stocks,
        default=config.stocks[:5],
        help="Choose stocks for your portfolio"
    )
    
    # Historical period
    days = st.slider(
        "Historical Period (days)",
        min_value=30,
        max_value=730,
        value=365,
        step=30,
        help="Number of days of historical data to analyze"
    )
    
    # Parallelization method
    parallel_method = st.selectbox(
        "Parallelization Method",
        ["multiprocessing", "openmp", "mpi"],
        help="Choose HPC acceleration method"
    )
    
    # Simulation parameters
    st.markdown("---")
    st.subheader("🎲 Monte Carlo Settings")
    
    num_simulations = st.number_input(
        "Number of Simulations",
        min_value=100,
        max_value=100000,
        value=1000,
        step=100,
        help="More simulations = more accurate but slower"
    )
    
    forecast_days = st.slider(
        "Forecast Period (days)",
        min_value=7,
        max_value=90,
        value=30,
        step=7,
        help="Number of days to forecast"
    )
    
    st.markdown("---")
    
    # Run Analysis Button
    if st.button("🚀 Run Analysis", type="primary", use_container_width=True):
        st.session_state.analysis_run = True
        st.rerun()

# Main content
if st.session_state.analysis_run:
    with st.spinner("🔄 Running portfolio analysis..."):
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            # Start performance tracking
            tracker.start_tracking()
            
            # Step 1: Load data
            status_text.text("📥 Loading historical data...")
            progress_bar.progress(25)
            historical_data = loader.download_historical_data(selected_stocks, days=days)
            
            # Step 2: Calculate features
            status_text.text("🔢 Calculating technical indicators...")
            progress_bar.progress(50)
            features = calculator.calculate_features_parallel(historical_data)
            
            # Step 3: Fetch real-time quotes
            status_text.text("💰 Fetching real-time prices...")
            progress_bar.progress(75)
            realtime_quotes = fetcher.get_quotes_batch(selected_stocks)
            
            # Step 4: Calculate risk
            status_text.text("⚠️ Calculating portfolio risk...")
            progress_bar.progress(90)
            correlation = risk_calc.calculate_correlation_matrix(features)
            volatility = risk_calc.calculate_volatility(features)
            portfolio_risk = risk_calc.calculate_portfolio_risk(features, forecast_days=forecast_days)
            
            # Stop performance tracking
            perf_metrics = tracker.stop_tracking(
                method=parallel_method,
                num_simulations=num_simulations,
                forecast_days=forecast_days,
                num_stocks=len(selected_stocks),
                historical_days=days
            )
            
            progress_bar.progress(100)
            status_text.text("✅ Analysis complete!")
            
            # Store results
            st.session_state.results = {
                'historical_data': historical_data,
                'features': features,
                'quotes': realtime_quotes,
                'correlation': correlation,
                'volatility': volatility,
                'portfolio_risk': portfolio_risk,
                'timestamp': datetime.now(),
                'performance_metrics': perf_metrics
            }
            
            time.sleep(1)
            progress_bar.empty()
            status_text.empty()
            
        except Exception as e:
            st.error(f"❌ Analysis failed: {str(e)}")
            st.stop()

# Display results
if st.session_state.results:
    results = st.session_state.results
    
    # Timestamp
    st.markdown(f"*Last updated: {results['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}*")
    st.markdown("---")
    
    # Real-time Prices Section
    st.markdown("## 💰 Real-Time Prices")
    
    # Show prices in a nice table format as fallback
    price_data = []
    for stock in selected_stocks:
        if results['quotes'].get(stock):
            q = results['quotes'][stock]
            price = q.get('price', 0) or 0
            change = q.get('change_percent', 0) or 0
            source = q.get('source', 'Finnhub')
            
            if price > 0:
                price_data.append({
                    'Stock': stock,
                    'Price': f"${price:.2f}",
                    'Change': f"{change:+.2f}%",
                    'Source': '📊 CSV' if source == 'csv' else '🟢 Live'
                })
            else:
                price_data.append({
                    'Stock': stock,
                    'Price': 'N/A',
                    'Change': 'N/A',
                    'Source': '⚪ N/A'
                })
    
    # Display as metrics in columns
    num_cols = min(5, len(price_data)) if len(price_data) > 0 else 1
    cols = st.columns(num_cols)
    for idx, data in enumerate(price_data):
        with cols[idx % num_cols]:
            change_str = data['Change'].replace('+', '').replace('%', '')
            try:
                change_val = float(change_str)
                delta_color = "normal"
            except:
                change_val = None
                delta_color = "off"
            
            st.metric(
                label=f"{data['Stock']} {data['Source']}",
                value=data['Price'],
                delta=data['Change'] if change_val is not None else None,
                delta_color=delta_color
            )
    
    st.markdown("---")
    
    # Risk Metrics Section
    st.markdown("## ⚠️ Portfolio Risk Metrics")
    
    risk = results['portfolio_risk']
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "📈 Expected Return",
            f"{risk.get('mean_return', 0):.2f}%",
            help="Average expected return over forecast period"
        )
    
    with col2:
        st.metric(
            "📊 Volatility",
            f"{risk.get('std_return', 0):.2f}%",
            help="Standard deviation of returns"
        )
    
    with col3:
        st.metric(
            "⚠️ VaR (95%)",
            f"{risk.get('var_95', 0):.2f}%",
            delta="Worst 5% scenario",
            delta_color="inverse",
            help="Maximum loss at 95% confidence"
        )
    
    with col4:
        st.metric(
            "🔴 VaR (99%)",
            f"{risk.get('var_99', 0):.2f}%",
            delta="Worst 1% scenario",
            delta_color="inverse",
            help="Maximum loss at 99% confidence"
        )
    
    # Additional Risk Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "💥 Expected Shortfall",
            f"{risk.get('expected_shortfall', 0):.2f}%",
            help="Average loss in worst 5% of scenarios"
        )
    
    with col2:
        st.metric(
            "📉 Min Return",
            f"{risk.get('min_return', 0):.2f}%",
            help="Worst case scenario"
        )
    
    with col3:
        st.metric(
            "📈 Max Return",
            f"{risk.get('max_return', 0):.2f}%",
            help="Best case scenario"
        )
    
    with col4:
        st.info(f"📅 Forecast: {forecast_days} days")
    
    st.markdown("---")
    
    # Volatility Chart
    st.markdown("## 📈 Volatility Analysis")
    
    vol_df = pd.DataFrame({
        'Stock': list(results['volatility'].keys()),
        'Volatility (%)': list(results['volatility'].values())
    })
    
    fig_vol = px.bar(
        vol_df,
        x='Stock',
        y='Volatility (%)',
        title='Stock Volatility Comparison',
        color='Volatility (%)',
        color_continuous_scale='Reds'
    )
    fig_vol.update_layout(height=400)
    st.plotly_chart(fig_vol, use_container_width=True)
    
    # Correlation Heatmap
    st.markdown("## 🔗 Correlation Matrix")
    
    # Convert correlation dict to DataFrame
    corr_stocks = list(results['correlation'].keys())
    corr_matrix = [[results['correlation'][s1][s2] for s2 in corr_stocks] for s1 in corr_stocks]
    
    fig_corr = go.Figure(data=go.Heatmap(
        z=corr_matrix,
        x=corr_stocks,
        y=corr_stocks,
        colorscale='RdBu',
        zmid=0,
        text=[[f"{val:.2f}" for val in row] for row in corr_matrix],
        texttemplate="%{text}",
        textfont={"size": 10},
        colorbar=dict(title="Correlation")
    ))
    
    fig_corr.update_layout(
        title='Stock Correlation Heatmap',
        height=600,
        xaxis_title="Stock",
        yaxis_title="Stock"
    )
    
    st.plotly_chart(fig_corr, use_container_width=True)
    
    # Performance Metrics Dashboard
    st.markdown("---")
    st.markdown("## ⚡ Performance Analytics")
    
    # Get performance metrics
    perf_metrics = results.get('performance_metrics')
    if perf_metrics:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "⏱️ Execution Time",
                f"{perf_metrics.execution_time:.2f}s",
                help="Total time to run analysis"
            )
        
        with col2:
            st.metric(
                "🚀 Throughput",
                f"{perf_metrics.throughput:.0f} sims/s",
                help="Simulations per second"
            )
        
        with col3:
            st.metric(
                "💻 CPU Usage",
                f"{perf_metrics.cpu_usage:.1f}%",
                help="Average CPU utilization"
            )
        
        with col4:
            st.metric(
                "🧠 Peak Memory",
                f"{perf_metrics.memory_peak:.1f}MB",
                help="Maximum memory used during execution"
            )
        
        st.markdown(f"**Method Used:** `{perf_metrics.method.upper()}`")
        st.markdown(f"**Configuration:** {perf_metrics.num_simulations} simulations | {perf_metrics.num_stocks} stocks | {perf_metrics.historical_days} historical days")
    
    st.markdown("---")
    
    # Performance Comparison Table
    if len(tracker.metrics_history) > 0:
        st.markdown("## 📊 Method Comparison")
        
        comparison_df = tracker.get_metrics_dataframe()
        
        # Display full metrics table
        st.markdown("### Detailed Metrics")
        st.dataframe(
            comparison_df[[
                'method', 'execution_time', 'throughput', 
                'cpu_usage', 'memory_peak', 'num_simulations'
            ]].style.format({
                'execution_time': '{:.2f}s',
                'throughput': '{:.0f}',
                'cpu_usage': '{:.1f}%',
                'memory_peak': '{:.1f}MB'
            })
        )
        
        # Performance insights
        st.markdown("### Performance Insights")
        insights = tracker.get_performance_insights()
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.success(f"**Fastest:** {insights['fastest_method'].upper()}\n{insights['fastest_time']}")
        
        with col2:
            st.info(f"**Best Throughput:** {insights['best_throughput'].upper()}\n{insights['highest_throughput']}")
        
        with col3:
            st.warning(f"**Lowest Memory:** {insights['lowest_memory'].upper()}\n{insights['lowest_memory_peak']}")
        
        # Comparison charts
        col1, col2 = st.columns(2)
        
        with col1:
            fig_time = px.bar(
                comparison_df,
                x='method',
                y='execution_time',
                title='Execution Time Comparison',
                color='execution_time',
                color_continuous_scale='Blues',
                labels={'execution_time': 'Time (seconds)', 'method': 'Method'}
            )
            fig_time.update_layout(height=400)
            st.plotly_chart(fig_time, use_container_width=True)
        
        with col2:
            fig_memory = px.bar(
                comparison_df,
                x='method',
                y='memory_peak',
                title='Peak Memory Usage Comparison',
                color='memory_peak',
                color_continuous_scale='Reds',
                labels={'memory_peak': 'Memory (MB)', 'method': 'Method'}
            )
            fig_memory.update_layout(height=400)
            st.plotly_chart(fig_memory, use_container_width=True)
        
        # Download performance data
        col1, col2 = st.columns(2)
        
        with col1:
            csv_data = comparison_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Performance CSV",
                data=csv_data,
                file_name=f"performance_metrics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        
        with col2:
            json_data = comparison_df.to_json(orient='records')
            st.download_button(
                label="📥 Download Performance JSON",
                data=json_data,
                file_name=f"performance_metrics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json"
            )
    
    st.markdown("---")
    st.markdown("---")
    st.markdown("## 📥 Export Results")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Create CSV report
        report_data = {
            'Metric': ['Expected Return', 'Volatility', 'VaR (95%)', 'VaR (99%)', 'Expected Shortfall'],
            'Value': [
                f"{risk.get('mean_return', 0):.2f}%",
                f"{risk.get('std_return', 0):.2f}%",
                f"{risk.get('var_95', 0):.2f}%",
                f"{risk.get('var_99', 0):.2f}%",
                f"{risk.get('expected_shortfall', 0):.2f}%"
            ]
        }
        report_df = pd.DataFrame(report_data)
        
        csv = report_df.to_csv(index=False)
        st.download_button(
            label="📄 Download CSV Report",
            data=csv,
            file_name=f"portfolio_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )
    
    with col2:
        st.download_button(
            label="📊 Download Volatility Data",
            data=vol_df.to_csv(index=False),
            file_name=f"volatility_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )

else:
    # Welcome screen
    st.info("👈 Configure your analysis in the sidebar and click '🚀 Run Analysis' to get started!")
    
    # Show example charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 Features")
        st.markdown("""
        - **Real-time Stock Prices** from Finnhub API
        - **Technical Indicators** (RSI, MACD, Moving Averages)
        - **Monte Carlo Simulations** with HPC acceleration
        - **Risk Metrics** (VaR, Expected Shortfall)
        - **Correlation Analysis**
        - **Interactive Visualizations**
        """)
    
    with col2:
        st.markdown("### ⚡ HPC Methods")
        st.markdown("""
        - **Multiprocessing**: Python parallel processing
        - **OpenMP**: CPU multi-threading (Numba)
        - **MPI**: Distributed computing
        - **GPU**: CUDA acceleration (if available)
        """)

# Footer
st.markdown("---")
st.markdown(
    '<div style="text-align: center; color: #888;">Built with Streamlit • Powered by HPC</div>',
    unsafe_allow_html=True
)