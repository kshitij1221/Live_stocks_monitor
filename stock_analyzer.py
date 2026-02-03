# """
# Professional Stock Analysis Application for Indian Markets
# Features: Technical Analysis, Predictions, Charts, and Professional Metrics
# Supports: NSE, BSE stocks in Indian Rupees (₹)
# """

# from flask import Flask, render_template, request, jsonify
# import pandas as pd
# import numpy as np
# from datetime import datetime, timedelta
# import json
# import base64
# from io import BytesIO
# import os
# import matplotlib
# matplotlib.use('Agg')
# import matplotlib.pyplot as plt
# import seaborn as sns

# # Get the directory where this script is located
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# # Initialize Flask with absolute paths
# app = Flask(__name__, 
#             template_folder=os.path.join(BASE_DIR, 'templates'),
#             static_folder=os.path.join(BASE_DIR, 'static'))

# # Indian Stock Market Configuration - Nifty 50 Stocks with Fundamentals
# NIFTY_50 = {
#     'RELIANCE': {'name': 'Reliance Industries', 'sector': 'Energy', 'base_price': 2850, 'volatility': 0.025, 
#                  'market_cap': 1925000, 'pe_ratio': 28.5, 'dividend_yield': 0.35, 'beta': 1.15, 'eps': 100.2},
#     'TCS': {'name': 'Tata Consultancy Services', 'sector': 'IT', 'base_price': 3950, 'volatility': 0.020,
#             'market_cap': 1445000, 'pe_ratio': 29.8, 'dividend_yield': 1.45, 'beta': 0.85, 'eps': 132.5},
#     'HDFCBANK': {'name': 'HDFC Bank', 'sector': 'Banking', 'base_price': 1650, 'volatility': 0.022,
#                  'market_cap': 1285000, 'pe_ratio': 18.5, 'dividend_yield': 1.25, 'beta': 1.05, 'eps': 89.2},
#     'INFY': {'name': 'Infosys', 'sector': 'IT', 'base_price': 1520, 'volatility': 0.023,
#              'market_cap': 635000, 'pe_ratio': 24.3, 'dividend_yield': 2.15, 'beta': 0.92, 'eps': 62.5},
#     'ICICIBANK': {'name': 'ICICI Bank', 'sector': 'Banking', 'base_price': 1150, 'volatility': 0.024,
#                   'market_cap': 808000, 'pe_ratio': 16.8, 'dividend_yield': 1.05, 'beta': 1.18, 'eps': 68.4},
#     'HINDUNILVR': {'name': 'Hindustan Unilever', 'sector': 'FMCG', 'base_price': 2420, 'volatility': 0.018,
#                    'market_cap': 569000, 'pe_ratio': 58.5, 'dividend_yield': 1.85, 'beta': 0.68, 'eps': 41.4},
#     'ITC': {'name': 'ITC Limited', 'sector': 'FMCG', 'base_price': 465, 'volatility': 0.020,
#             'market_cap': 579000, 'pe_ratio': 28.2, 'dividend_yield': 4.25, 'beta': 0.75, 'eps': 16.5},
#     'SBIN': {'name': 'State Bank of India', 'sector': 'Banking', 'base_price': 785, 'volatility': 0.028,
#              'market_cap': 701000, 'pe_ratio': 12.5, 'dividend_yield': 1.85, 'beta': 1.32, 'eps': 62.8},
#     'BHARTIARTL': {'name': 'Bharti Airtel', 'sector': 'Telecom', 'base_price': 1545, 'volatility': 0.025,
#                    'market_cap': 926000, 'pe_ratio': 68.5, 'dividend_yield': 0.65, 'beta': 1.08, 'eps': 22.5},
#     'BAJFINANCE': {'name': 'Bajaj Finance', 'sector': 'Finance', 'base_price': 7250, 'volatility': 0.030,
#                    'market_cap': 448000, 'pe_ratio': 32.5, 'dividend_yield': 0.45, 'beta': 1.42, 'eps': 223.1},
#     'LT': {'name': 'Larsen & Toubro', 'sector': 'Infrastructure', 'base_price': 3580, 'volatility': 0.026,
#            'market_cap': 495000, 'pe_ratio': 35.8, 'dividend_yield': 0.85, 'beta': 1.15, 'eps': 100.0},
#     'HCLTECH': {'name': 'HCL Technologies', 'sector': 'IT', 'base_price': 1285, 'volatility': 0.022,
#                 'market_cap': 349000, 'pe_ratio': 22.5, 'dividend_yield': 3.25, 'beta': 0.88, 'eps': 57.1},
#     'ASIANPAINT': {'name': 'Asian Paints', 'sector': 'Paints', 'base_price': 2890, 'volatility': 0.021,
#                    'market_cap': 277000, 'pe_ratio': 58.2, 'dividend_yield': 0.65, 'beta': 0.82, 'eps': 49.7},
#     'WIPRO': {'name': 'Wipro', 'sector': 'IT', 'base_price': 485, 'volatility': 0.024,
#               'market_cap': 265000, 'pe_ratio': 21.8, 'dividend_yield': 1.85, 'beta': 0.95, 'eps': 22.3},
#     'MARUTI': {'name': 'Maruti Suzuki', 'sector': 'Auto', 'base_price': 12450, 'volatility': 0.027,
#                'market_cap': 376000, 'pe_ratio': 28.5, 'dividend_yield': 0.95, 'beta': 1.22, 'eps': 437.0},
#     'KOTAKBANK': {'name': 'Kotak Mahindra Bank', 'sector': 'Banking', 'base_price': 1785, 'volatility': 0.023,
#                   'market_cap': 355000, 'pe_ratio': 17.2, 'dividend_yield': 0.45, 'beta': 1.08, 'eps': 103.8},
#     'TITAN': {'name': 'Titan Company', 'sector': 'Consumer Goods', 'base_price': 3420, 'volatility': 0.026,
#               'market_cap': 303000, 'pe_ratio': 88.5, 'dividend_yield': 0.35, 'beta': 0.95, 'eps': 38.6},
#     'SUNPHARMA': {'name': 'Sun Pharma', 'sector': 'Pharma', 'base_price': 1685, 'volatility': 0.022,
#                   'market_cap': 404000, 'pe_ratio': 38.5, 'dividend_yield': 0.45, 'beta': 0.85, 'eps': 43.8},
#     'AXISBANK': {'name': 'Axis Bank', 'sector': 'Banking', 'base_price': 1095, 'volatility': 0.026,
#                  'market_cap': 338000, 'pe_ratio': 14.5, 'dividend_yield': 0.85, 'beta': 1.25, 'eps': 75.5},
#     'TATAMOTORS': {'name': 'Tata Motors', 'sector': 'Auto', 'base_price': 985, 'volatility': 0.032,
#                    'market_cap': 362000, 'pe_ratio': 18.5, 'dividend_yield': 0.25, 'beta': 1.58, 'eps': 53.2},
#     'TATASTEEL': {'name': 'Tata Steel', 'sector': 'Metals', 'base_price': 145, 'volatility': 0.030,
#                   'market_cap': 178000, 'pe_ratio': 45.2, 'dividend_yield': 2.15, 'beta': 1.45, 'eps': 3.2},
#     'NTPC': {'name': 'NTPC Limited', 'sector': 'Power', 'base_price': 385, 'volatility': 0.024,
#              'market_cap': 374000, 'pe_ratio': 18.5, 'dividend_yield': 3.25, 'beta': 0.92, 'eps': 20.8},
#     'POWERGRID': {'name': 'Power Grid Corp', 'sector': 'Power', 'base_price': 325, 'volatility': 0.020,
#                   'market_cap': 305000, 'pe_ratio': 12.8, 'dividend_yield': 3.85, 'beta': 0.75, 'eps': 25.4},
#     'ULTRACEMCO': {'name': 'UltraTech Cement', 'sector': 'Cement', 'base_price': 10250, 'volatility': 0.026,
#                    'market_cap': 299000, 'pe_ratio': 48.5, 'dividend_yield': 0.55, 'beta': 1.12, 'eps': 211.3},
#     'ADANIENT': {'name': 'Adani Enterprises', 'sector': 'Infrastructure', 'base_price': 2750, 'volatility': 0.035,
#                  'market_cap': 318000, 'pe_ratio': 125.5, 'dividend_yield': 0.15, 'beta': 1.85, 'eps': 21.9},
#     'ONGC': {'name': 'Oil & Natural Gas Corp', 'sector': 'Oil & Gas', 'base_price': 285, 'volatility': 0.028,
#              'market_cap': 359000, 'pe_ratio': 8.5, 'dividend_yield': 5.25, 'beta': 1.22, 'eps': 33.5},
#     'TECHM': {'name': 'Tech Mahindra', 'sector': 'IT', 'base_price': 1245, 'volatility': 0.025,
#               'market_cap': 121000, 'pe_ratio': 28.5, 'dividend_yield': 2.45, 'beta': 1.05, 'eps': 43.7},
#     'BAJAJFINSV': {'name': 'Bajaj Finserv', 'sector': 'Finance', 'base_price': 1685, 'volatility': 0.028,
#                    'market_cap': 269000, 'pe_ratio': 18.2, 'dividend_yield': 0.85, 'beta': 1.35, 'eps': 92.6},
#     'M&M': {'name': 'Mahindra & Mahindra', 'sector': 'Auto', 'base_price': 2850, 'volatility': 0.029,
#             'market_cap': 353000, 'pe_ratio': 28.5, 'dividend_yield': 0.75, 'beta': 1.28, 'eps': 100.0},
#     'DRREDDY': {'name': 'Dr Reddy\'s Labs', 'sector': 'Pharma', 'base_price': 1285, 'volatility': 0.024,
#                 'market_cap': 213000, 'pe_ratio': 22.5, 'dividend_yield': 0.85, 'beta': 0.78, 'eps': 57.1},
#     'NESTLEIND': {'name': 'Nestle India', 'sector': 'FMCG', 'base_price': 2580, 'volatility': 0.019,
#                   'market_cap': 249000, 'pe_ratio': 78.5, 'dividend_yield': 1.85, 'beta': 0.62, 'eps': 32.9},
#     'COALINDIA': {'name': 'Coal India', 'sector': 'Mining', 'base_price': 425, 'volatility': 0.025,
#                   'market_cap': 262000, 'pe_ratio': 8.2, 'dividend_yield': 4.85, 'beta': 0.88, 'eps': 51.8},
#     'JSWSTEEL': {'name': 'JSW Steel', 'sector': 'Metals', 'base_price': 895, 'volatility': 0.029,
#                  'market_cap': 216000, 'pe_ratio': 35.8, 'dividend_yield': 1.25, 'beta': 1.42, 'eps': 25.0},
#     'HINDALCO': {'name': 'Hindalco Industries', 'sector': 'Metals', 'base_price': 645, 'volatility': 0.028,
#                  'market_cap': 144000, 'pe_ratio': 18.5, 'dividend_yield': 1.85, 'beta': 1.38, 'eps': 34.9},
#     'INDUSINDBK': {'name': 'IndusInd Bank', 'sector': 'Banking', 'base_price': 1385, 'volatility': 0.027,
#                    'market_cap': 108000, 'pe_ratio': 12.8, 'dividend_yield': 1.15, 'beta': 1.45, 'eps': 108.2},
#     'APOLLOHOSP': {'name': 'Apollo Hospitals', 'sector': 'Healthcare', 'base_price': 6450, 'volatility': 0.024,
#                    'market_cap': 93000, 'pe_ratio': 88.5, 'dividend_yield': 0.15, 'beta': 0.82, 'eps': 72.9},
#     'DIVISLAB': {'name': 'Divi\'s Laboratories', 'sector': 'Pharma', 'base_price': 3850, 'volatility': 0.023,
#                  'market_cap': 102000, 'pe_ratio': 58.5, 'dividend_yield': 0.65, 'beta': 0.75, 'eps': 65.8},
#     'ADANIPORTS': {'name': 'Adani Ports', 'sector': 'Infrastructure', 'base_price': 1285, 'volatility': 0.032,
#                    'market_cap': 280000, 'pe_ratio': 48.5, 'dividend_yield': 0.85, 'beta': 1.55, 'eps': 26.5},
#     'EICHERMOT': {'name': 'Eicher Motors', 'sector': 'Auto', 'base_price': 4850, 'volatility': 0.028,
#                   'market_cap': 132000, 'pe_ratio': 38.5, 'dividend_yield': 0.75, 'beta': 1.22, 'eps': 126.0},
#     'GRASIM': {'name': 'Grasim Industries', 'sector': 'Cement', 'base_price': 2450, 'volatility': 0.026,
#                'market_cap': 163000, 'pe_ratio': 18.5, 'dividend_yield': 1.25, 'beta': 1.15, 'eps': 132.4},
#     'CIPLA': {'name': 'Cipla', 'sector': 'Pharma', 'base_price': 1485, 'volatility': 0.023,
#               'market_cap': 120000, 'pe_ratio': 28.5, 'dividend_yield': 1.15, 'beta': 0.82, 'eps': 52.1},
#     'HEROMOTOCO': {'name': 'Hero MotoCorp', 'sector': 'Auto', 'base_price': 4750, 'volatility': 0.025,
#                    'market_cap': 95000, 'pe_ratio': 28.5, 'dividend_yield': 2.15, 'beta': 1.08, 'eps': 166.7},
#     'BRITANNIA': {'name': 'Britannia Industries', 'sector': 'FMCG', 'base_price': 5250, 'volatility': 0.021,
#                   'market_cap': 126000, 'pe_ratio': 58.5, 'dividend_yield': 1.25, 'beta': 0.72, 'eps': 89.7},
#     'SBILIFE': {'name': 'SBI Life Insurance', 'sector': 'Insurance', 'base_price': 1585, 'volatility': 0.024,
#                 'market_cap': 159000, 'pe_ratio': 68.5, 'dividend_yield': 0.45, 'beta': 0.95, 'eps': 23.1},
#     'TATACONSUM': {'name': 'Tata Consumer Products', 'sector': 'FMCG', 'base_price': 985, 'volatility': 0.022,
#                    'market_cap': 92000, 'pe_ratio': 78.5, 'dividend_yield': 1.15, 'beta': 0.78, 'eps': 12.5},
#     'BPCL': {'name': 'Bharat Petroleum', 'sector': 'Oil & Gas', 'base_price': 595, 'volatility': 0.027,
#              'market_cap': 129000, 'pe_ratio': 8.5, 'dividend_yield': 4.25, 'beta': 1.32, 'eps': 70.0},
#     'SHRIRAMFIN': {'name': 'Shriram Finance', 'sector': 'Finance', 'base_price': 2850, 'volatility': 0.028,
#                    'market_cap': 108000, 'pe_ratio': 12.5, 'dividend_yield': 1.85, 'beta': 1.28, 'eps': 228.0},
#     'HDFCLIFE': {'name': 'HDFC Life Insurance', 'sector': 'Insurance', 'base_price': 685, 'volatility': 0.023,
#                  'market_cap': 147000, 'pe_ratio': 78.5, 'dividend_yield': 0.65, 'beta': 0.92, 'eps': 8.7},
#     'BAJAJ-AUTO': {'name': 'Bajaj Auto', 'sector': 'Auto', 'base_price': 9450, 'volatility': 0.026,
#                    'market_cap': 273000, 'pe_ratio': 38.5, 'dividend_yield': 2.15, 'beta': 1.12, 'eps': 245.5},
#     'LTIM': {'name': 'LTIMindtree', 'sector': 'IT', 'base_price': 5850, 'volatility': 0.024,
#              'market_cap': 173000, 'pe_ratio': 38.5, 'dividend_yield': 1.85, 'beta': 0.95, 'eps': 151.9},
# }

# # Additional Nifty 100 stocks (50 more to make 100 total)
# NIFTY_NEXT_50 = {
#     'VEDL': {'name': 'Vedanta Limited', 'sector': 'Metals', 'base_price': 385, 'volatility': 0.035},
#     'GODREJCP': {'name': 'Godrej Consumer Products', 'sector': 'FMCG', 'base_price': 1185, 'volatility': 0.022},
#     'DABUR': {'name': 'Dabur India', 'sector': 'FMCG', 'base_price': 585, 'volatility': 0.020},
#     'MARICO': {'name': 'Marico Limited', 'sector': 'FMCG', 'base_price': 625, 'volatility': 0.021},
#     'DLF': {'name': 'DLF Limited', 'sector': 'Real Estate', 'base_price': 885, 'volatility': 0.030},
#     'PIDILITIND': {'name': 'Pidilite Industries', 'sector': 'Chemicals', 'base_price': 2950, 'volatility': 0.022},
#     'SIEMENS': {'name': 'Siemens India', 'sector': 'Industrial', 'base_price': 6850, 'volatility': 0.025},
#     'AMBUJACEM': {'name': 'Ambuja Cements', 'sector': 'Cement', 'base_price': 585, 'volatility': 0.027},
#     'BANKBARODA': {'name': 'Bank of Baroda', 'sector': 'Banking', 'base_price': 245, 'volatility': 0.029},
#     'BOSCHLTD': {'name': 'Bosch Limited', 'sector': 'Auto Components', 'base_price': 32500, 'volatility': 0.024},
#     'HAVELLS': {'name': 'Havells India', 'sector': 'Electricals', 'base_price': 1685, 'volatility': 0.023},
#     'COLPAL': {'name': 'Colgate-Palmolive India', 'sector': 'FMCG', 'base_price': 2950, 'volatility': 0.019},
#     'MCDOWELL-N': {'name': 'United Spirits', 'sector': 'Beverages', 'base_price': 1185, 'volatility': 0.024},
#     'ADANIGREEN': {'name': 'Adani Green Energy', 'sector': 'Power', 'base_price': 1785, 'volatility': 0.040},
#     'TORNTPHARM': {'name': 'Torrent Pharmaceuticals', 'sector': 'Pharma', 'base_price': 3250, 'volatility': 0.023},
#     'INDIGO': {'name': 'InterGlobe Aviation', 'sector': 'Aviation', 'base_price': 3850, 'volatility': 0.032},
#     'PNB': {'name': 'Punjab National Bank', 'sector': 'Banking', 'base_price': 125, 'volatility': 0.031},
#     'TATAPOWER': {'name': 'Tata Power', 'sector': 'Power', 'base_price': 425, 'volatility': 0.028},
#     'LUPIN': {'name': 'Lupin Limited', 'sector': 'Pharma', 'base_price': 1885, 'volatility': 0.025},
#     'BIOCON': {'name': 'Biocon Limited', 'sector': 'Pharma', 'base_price': 325, 'volatility': 0.027},
#     'SAIL': {'name': 'Steel Authority of India', 'sector': 'Metals', 'base_price': 125, 'volatility': 0.032},
#     'MOTHERSON': {'name': 'Samvardhana Motherson', 'sector': 'Auto Components', 'base_price': 145, 'volatility': 0.028},
#     'BANDHANBNK': {'name': 'Bandhan Bank', 'sector': 'Banking', 'base_price': 225, 'volatility': 0.030},
#     'IDBI': {'name': 'IDBI Bank', 'sector': 'Banking', 'base_price': 85, 'volatility': 0.033},
#     'JINDALSTEL': {'name': 'Jindal Steel & Power', 'sector': 'Metals', 'base_price': 925, 'volatility': 0.031},
#     'LICHSGFIN': {'name': 'LIC Housing Finance', 'sector': 'Finance', 'base_price': 585, 'volatility': 0.026},
#     'IRCTC': {'name': 'Indian Railway Catering', 'sector': 'Tourism', 'base_price': 885, 'volatility': 0.029},
#     'PAGEIND': {'name': 'Page Industries', 'sector': 'Textiles', 'base_price': 42500, 'volatility': 0.026},
#     'BERGEPAINT': {'name': 'Berger Paints', 'sector': 'Paints', 'base_price': 485, 'volatility': 0.022},
#     'TRENT': {'name': 'Trent Limited', 'sector': 'Retail', 'base_price': 4850, 'volatility': 0.028},
#     'ZOMATO': {'name': 'Zomato Limited', 'sector': 'Food Delivery', 'base_price': 225, 'volatility': 0.035},
#     'PAYTM': {'name': 'Paytm', 'sector': 'Fintech', 'base_price': 885, 'volatility': 0.038},
#     'NYKAA': {'name': 'Nykaa', 'sector': 'E-commerce', 'base_price': 185, 'volatility': 0.034},
#     'DMART': {'name': 'Avenue Supermarts (DMart)', 'sector': 'Retail', 'base_price': 4250, 'volatility': 0.025},
#     'POLICYBZR': {'name': 'PB Fintech (Policybazaar)', 'sector': 'Fintech', 'base_price': 1485, 'volatility': 0.036},
#     'MUTHOOTFIN': {'name': 'Muthoot Finance', 'sector': 'Finance', 'base_price': 1685, 'volatility': 0.027},
#     'CHOLAFIN': {'name': 'Cholamandalam Investment', 'sector': 'Finance', 'base_price': 1385, 'volatility': 0.026},
#     'TVSMOTOR': {'name': 'TVS Motor Company', 'sector': 'Auto', 'base_price': 2450, 'volatility': 0.027},
#     'CUMMINSIND': {'name': 'Cummins India', 'sector': 'Industrial', 'base_price': 3250, 'volatility': 0.024},
#     'ESCORTS': {'name': 'Escorts Kubota', 'sector': 'Auto', 'base_price': 3850, 'volatility': 0.028},
#     'ABBOTINDIA': {'name': 'Abbott India', 'sector': 'Pharma', 'base_price': 27500, 'volatility': 0.021},
#     'AUROPHARMA': {'name': 'Aurobindo Pharma', 'sector': 'Pharma', 'base_price': 1285, 'volatility': 0.024},
#     'SBICARD': {'name': 'SBI Cards', 'sector': 'Finance', 'base_price': 785, 'volatility': 0.028},
#     'MPHASIS': {'name': 'Mphasis Limited', 'sector': 'IT', 'base_price': 2850, 'volatility': 0.025},
#     'PERSISTENT': {'name': 'Persistent Systems', 'sector': 'IT', 'base_price': 5650, 'volatility': 0.027},
#     'COFORGE': {'name': 'Coforge Limited', 'sector': 'IT', 'base_price': 6250, 'volatility': 0.026},
#     'LTF': {'name': 'L&T Finance Holdings', 'sector': 'Finance', 'base_price': 145, 'volatility': 0.029},
#     'RECLTD': {'name': 'REC Limited', 'sector': 'Finance', 'base_price': 485, 'volatility': 0.027},
#     'PFC': {'name': 'Power Finance Corp', 'sector': 'Finance', 'base_price': 425, 'volatility': 0.026},
#     'IPCALAB': {'name': 'IPCA Laboratories', 'sector': 'Pharma', 'base_price': 1485, 'volatility': 0.024},
# }

# # Combine all stocks
# INDIAN_STOCKS = {**NIFTY_50, **NIFTY_NEXT_50}

# class StockAnalyzer:
#     def __init__(self):
#         self.data = None
#         self.currency = '₹'
#         self.market = 'NSE'
        
#     def generate_sample_data(self, ticker, days=365):
#         """Generate realistic sample stock data for Indian markets"""
#         ticker = ticker.upper()
        
#         # Check if it's a known Indian stock
#         if ticker in INDIAN_STOCKS:
#             stock_info = INDIAN_STOCKS[ticker]
#             base_price = stock_info['base_price']
#             volatility = base_price * stock_info['volatility']
#             stock_name = stock_info['name']
#             sector = stock_info.get('sector', 'General')
#         else:
#             # Default for unknown tickers
#             np.random.seed(hash(ticker) % 2**32)
#             base_price = np.random.uniform(100, 5000)
#             volatility = base_price * 0.025
#             stock_name = ticker
#             sector = 'Unknown'
        
#         # Generate dates (excluding weekends for Indian markets)
#         dates = []
#         current_date = datetime.now()
#         trading_days = 0
#         day_count = 0
        
#         while trading_days < days:
#             check_date = current_date - timedelta(days=day_count)
#             # Skip Saturdays (5) and Sundays (6)
#             if check_date.weekday() < 5:
#                 dates.append(check_date)
#                 trading_days += 1
#             day_count += 1
        
#         dates = sorted(dates)
        
#         # Generate realistic price data with Indian market characteristics
#         np.random.seed(hash(ticker) % 2**32)
#         trend = np.random.uniform(-0.0003, 0.0008)  # Slightly positive bias for Indian markets
        
#         prices = [base_price]
#         for i in range(1, len(dates)):
#             # Indian market tends to have higher volatility
#             change = np.random.normal(trend * base_price, volatility)
#             new_price = max(prices[-1] + change, base_price * 0.3)  # Don't go below 30% of base
#             prices.append(new_price)
        
#         # Generate OHLC data
#         df = pd.DataFrame({
#             'Date': dates,
#             'Open': prices,
#             'High': [p * np.random.uniform(1.00, 1.04) for p in prices],
#             'Low': [p * np.random.uniform(0.96, 1.00) for p in prices],
#             'Close': [p * np.random.uniform(0.98, 1.02) for p in prices],
#             'Volume': [np.random.randint(500000, 20000000) for _ in range(len(dates))]
#         })
        
#         df['High'] = df[['Open', 'Close', 'High']].max(axis=1)
#         df['Low'] = df[['Open', 'Close', 'Low']].min(axis=1)
        
#         return df, stock_name
    
#     def calculate_technical_indicators(self, df):
#         """Calculate comprehensive technical indicators"""
#         # Make a copy to avoid modifying original
#         df = df.copy()
        
#         # Simple Moving Averages
#         df['SMA_20'] = df['Close'].rolling(window=20).mean()
#         df['SMA_50'] = df['Close'].rolling(window=50).mean()
#         df['SMA_200'] = df['Close'].rolling(window=200).mean()
        
#         # Exponential Moving Averages
#         df['EMA_12'] = df['Close'].ewm(span=12, adjust=False).mean()
#         df['EMA_26'] = df['Close'].ewm(span=26, adjust=False).mean()
        
#         # MACD
#         df['MACD'] = df['EMA_12'] - df['EMA_26']
#         df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
#         df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
        
#         # RSI (Relative Strength Index)
#         delta = df['Close'].diff()
#         gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
#         loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
#         rs = gain / loss
#         df['RSI'] = 100 - (100 / (1 + rs))
        
#         # Bollinger Bands
#         df['BB_Middle'] = df['Close'].rolling(window=20).mean()
#         bb_std = df['Close'].rolling(window=20).std()
#         df['BB_Upper'] = df['BB_Middle'] + (bb_std * 2)
#         df['BB_Lower'] = df['BB_Middle'] - (bb_std * 2)
        
#         # ATR (Average True Range)
#         high_low = df['High'] - df['Low']
#         high_close = np.abs(df['High'] - df['Close'].shift())
#         low_close = np.abs(df['Low'] - df['Close'].shift())
#         ranges = pd.concat([high_low, high_close, low_close], axis=1)
#         true_range = ranges.max(axis=1)
#         df['ATR'] = true_range.rolling(14).mean()
        
#         # Stochastic Oscillator
#         low_14 = df['Low'].rolling(window=14).min()
#         high_14 = df['High'].rolling(window=14).max()
#         df['Stochastic_%K'] = 100 * ((df['Close'] - low_14) / (high_14 - low_14))
#         df['Stochastic_%D'] = df['Stochastic_%K'].rolling(window=3).mean()
        
#         # On-Balance Volume (OBV)
#         df['OBV'] = (np.sign(df['Close'].diff()) * df['Volume']).fillna(0).cumsum()
        
#         # Volume Moving Average
#         df['Volume_SMA_20'] = df['Volume'].rolling(window=20).mean()
        
#         return df
    
#     def predict_prices(self, df, days=30):
#         """Simple prediction using linear regression and moving averages"""
#         # Use last 60 days for prediction
#         recent_data = df.tail(60).copy()
        
#         # Linear regression on closing prices
#         X = np.arange(len(recent_data)).reshape(-1, 1)
#         y = recent_data['Close'].values
        
#         # Simple linear regression
#         X_mean = X.mean()
#         y_mean = y.mean()
        
#         numerator = ((X - X_mean) * (y - y_mean)).sum()
#         denominator = ((X - X_mean) ** 2).sum()
#         slope = numerator / denominator
#         intercept = y_mean - slope * X_mean
        
#         # Generate predictions
#         future_X = np.arange(len(recent_data), len(recent_data) + days).reshape(-1, 1)
#         predictions = slope * future_X + intercept
        
#         # Add some variance based on historical volatility
#         volatility = recent_data['Close'].std()
        
#         # Create prediction dataframe
#         last_date = df['Date'].iloc[-1]
#         future_dates = pd.date_range(start=last_date + timedelta(days=1), periods=days, freq='D')
        
#         pred_df = pd.DataFrame({
#             'Date': future_dates,
#             'Predicted_Price': predictions.flatten(),
#             'Upper_Bound': predictions.flatten() + (1.96 * volatility),
#             'Lower_Bound': predictions.flatten() - (1.96 * volatility)
#         })
        
#         return pred_df
    
#     def calculate_statistics(self, df):
#         """Calculate comprehensive statistical metrics"""
#         current_price = df['Close'].iloc[-1]
#         prev_price = df['Close'].iloc[-2]
        
#         # Returns
#         daily_returns = df['Close'].pct_change()
        
#         stats = {
#             'current_price': round(current_price, 2),
#             'daily_change': round(current_price - prev_price, 2),
#             'daily_change_pct': round(((current_price - prev_price) / prev_price) * 100, 2),
#             'open': round(df['Open'].iloc[-1], 2),
#             'high': round(df['High'].iloc[-1], 2),
#             'low': round(df['Low'].iloc[-1], 2),
#             'volume': int(df['Volume'].iloc[-1]),
            
#             # Moving averages
#             'sma_20': round(df['SMA_20'].iloc[-1], 2) if pd.notna(df['SMA_20'].iloc[-1]) else None,
#             'sma_50': round(df['SMA_50'].iloc[-1], 2) if pd.notna(df['SMA_50'].iloc[-1]) else None,
#             'sma_200': round(df['SMA_200'].iloc[-1], 2) if pd.notna(df['SMA_200'].iloc[-1]) else None,
            
#             # Technical indicators
#             'rsi': round(df['RSI'].iloc[-1], 2) if pd.notna(df['RSI'].iloc[-1]) else None,
#             'macd': round(df['MACD'].iloc[-1], 2) if pd.notna(df['MACD'].iloc[-1]) else None,
#             'macd_signal': round(df['MACD_Signal'].iloc[-1], 2) if pd.notna(df['MACD_Signal'].iloc[-1]) else None,
            
#             # Bollinger Bands
#             'bb_upper': round(df['BB_Upper'].iloc[-1], 2) if pd.notna(df['BB_Upper'].iloc[-1]) else None,
#             'bb_middle': round(df['BB_Middle'].iloc[-1], 2) if pd.notna(df['BB_Middle'].iloc[-1]) else None,
#             'bb_lower': round(df['BB_Lower'].iloc[-1], 2) if pd.notna(df['BB_Lower'].iloc[-1]) else None,
            
#             # Volatility
#             'volatility': round(daily_returns.std() * np.sqrt(252) * 100, 2),  # Annualized
#             'atr': round(df['ATR'].iloc[-1], 2) if pd.notna(df['ATR'].iloc[-1]) else None,
            
#             # Performance metrics
#             'week_change': round(((df['Close'].iloc[-1] / df['Close'].iloc[-5]) - 1) * 100, 2) if len(df) >= 5 else None,
#             'month_change': round(((df['Close'].iloc[-1] / df['Close'].iloc[-20]) - 1) * 100, 2) if len(df) >= 20 else None,
#             'year_change': round(((df['Close'].iloc[-1] / df['Close'].iloc[-252]) - 1) * 100, 2) if len(df) >= 252 else None,
            
#             # Range
#             '52_week_high': round(df['High'].tail(252).max(), 2) if len(df) >= 252 else round(df['High'].max(), 2),
#             '52_week_low': round(df['Low'].tail(252).min(), 2) if len(df) >= 252 else round(df['Low'].min(), 2),
            
#             # Volume
#             'avg_volume': int(df['Volume'].tail(20).mean()),
#         }
        
#         return stats
    
#     def generate_trading_signals(self, df):
#         """Generate trading signals based on technical indicators"""
#         signals = []
        
#         latest = df.iloc[-1]
        
#         # RSI signals
#         if pd.notna(latest['RSI']):
#             if latest['RSI'] < 30:
#                 signals.append({'type': 'BUY', 'indicator': 'RSI', 'value': round(latest['RSI'], 2), 'reason': 'Oversold condition'})
#             elif latest['RSI'] > 70:
#                 signals.append({'type': 'SELL', 'indicator': 'RSI', 'value': round(latest['RSI'], 2), 'reason': 'Overbought condition'})
        
#         # MACD signals
#         if pd.notna(latest['MACD']) and pd.notna(latest['MACD_Signal']):
#             if latest['MACD'] > latest['MACD_Signal'] and df['MACD'].iloc[-2] <= df['MACD_Signal'].iloc[-2]:
#                 signals.append({'type': 'BUY', 'indicator': 'MACD', 'value': 'Bullish crossover', 'reason': 'MACD crossed above signal line'})
#             elif latest['MACD'] < latest['MACD_Signal'] and df['MACD'].iloc[-2] >= df['MACD_Signal'].iloc[-2]:
#                 signals.append({'type': 'SELL', 'indicator': 'MACD', 'value': 'Bearish crossover', 'reason': 'MACD crossed below signal line'})
        
#         # Moving Average signals
#         if pd.notna(latest['SMA_20']) and pd.notna(latest['SMA_50']):
#             if latest['Close'] > latest['SMA_20'] > latest['SMA_50']:
#                 signals.append({'type': 'BUY', 'indicator': 'MA', 'value': 'Bullish trend', 'reason': 'Price above both 20 and 50 SMA'})
#             elif latest['Close'] < latest['SMA_20'] < latest['SMA_50']:
#                 signals.append({'type': 'SELL', 'indicator': 'MA', 'value': 'Bearish trend', 'reason': 'Price below both 20 and 50 SMA'})
        
#         # Bollinger Bands signals
#         if pd.notna(latest['BB_Upper']) and pd.notna(latest['BB_Lower']):
#             if latest['Close'] < latest['BB_Lower']:
#                 signals.append({'type': 'BUY', 'indicator': 'BB', 'value': 'Below lower band', 'reason': 'Price below lower Bollinger Band'})
#             elif latest['Close'] > latest['BB_Upper']:
#                 signals.append({'type': 'SELL', 'indicator': 'BB', 'value': 'Above upper band', 'reason': 'Price above upper Bollinger Band'})
        
#         return signals
    
#     def create_price_chart(self, df, predictions=None, ticker=''):
#         """Create comprehensive price chart with indicators for Indian markets"""
#         fig, axes = plt.subplots(4, 1, figsize=(14, 12), gridspec_kw={'height_ratios': [3, 1, 1, 1]})
        
#         # Plot 1: Price and Moving Averages
#         ax1 = axes[0]
#         ax1.plot(df['Date'], df['Close'], label='Close Price', color='#2E86AB', linewidth=2)
        
#         if 'SMA_20' in df.columns:
#             ax1.plot(df['Date'], df['SMA_20'], label='SMA 20', color='#A23B72', alpha=0.7)
#         if 'SMA_50' in df.columns:
#             ax1.plot(df['Date'], df['SMA_50'], label='SMA 50', color='#F18F01', alpha=0.7)
#         if 'SMA_200' in df.columns:
#             ax1.plot(df['Date'], df['SMA_200'], label='SMA 200', color='#C73E1D', alpha=0.7)
        
#         # Bollinger Bands
#         if 'BB_Upper' in df.columns:
#             ax1.fill_between(df['Date'], df['BB_Lower'], df['BB_Upper'], alpha=0.1, color='gray', label='Bollinger Bands')
#             ax1.plot(df['Date'], df['BB_Upper'], color='gray', alpha=0.3, linestyle='--', linewidth=1)
#             ax1.plot(df['Date'], df['BB_Lower'], color='gray', alpha=0.3, linestyle='--', linewidth=1)
        
#         # Add predictions if available
#         if predictions is not None:
#             ax1.plot(predictions['Date'], predictions['Predicted_Price'], 
#                     label='Predicted Price', color='#06D6A0', linestyle='--', linewidth=2)
#             ax1.fill_between(predictions['Date'], predictions['Lower_Bound'], predictions['Upper_Bound'], 
#                             alpha=0.2, color='#06D6A0', label='Prediction Range')
        
#         ax1.set_ylabel('Price (₹)', fontsize=10, fontweight='bold')
#         title = f'{ticker} - NSE Stock Price Analysis with Technical Indicators'
#         ax1.set_title(title, fontsize=12, fontweight='bold')
#         ax1.legend(loc='best', fontsize=8)
#         ax1.grid(True, alpha=0.3)
        
#         # Plot 2: Volume
#         ax2 = axes[1]
#         colors = ['green' if df['Close'].iloc[i] >= df['Open'].iloc[i] else 'red' 
#                  for i in range(len(df))]
#         ax2.bar(df['Date'], df['Volume'], color=colors, alpha=0.6)
#         if 'Volume_SMA_20' in df.columns:
#             ax2.plot(df['Date'], df['Volume_SMA_20'], color='blue', linewidth=1.5, label='Volume MA 20')
#         ax2.set_ylabel('Volume (Shares)', fontsize=10, fontweight='bold')
#         ax2.legend(loc='best', fontsize=8)
#         ax2.grid(True, alpha=0.3)
        
#         # Format volume axis
#         ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x/100000)}L' if x >= 100000 else f'{int(x/1000)}K'))
        
#         # Plot 3: RSI
#         ax3 = axes[2]
#         if 'RSI' in df.columns:
#             ax3.plot(df['Date'], df['RSI'], color='purple', linewidth=1.5)
#             ax3.axhline(y=70, color='r', linestyle='--', alpha=0.5, label='Overbought (70)')
#             ax3.axhline(y=30, color='g', linestyle='--', alpha=0.5, label='Oversold (30)')
#             ax3.fill_between(df['Date'], 30, 70, alpha=0.1, color='gray')
#             ax3.set_ylabel('RSI', fontsize=10, fontweight='bold')
#             ax3.set_ylim(0, 100)
#             ax3.legend(loc='best', fontsize=8)
#             ax3.grid(True, alpha=0.3)
        
#         # Plot 4: MACD
#         ax4 = axes[3]
#         if 'MACD' in df.columns:
#             ax4.plot(df['Date'], df['MACD'], label='MACD', color='blue', linewidth=1.5)
#             ax4.plot(df['Date'], df['MACD_Signal'], label='Signal', color='red', linewidth=1.5)
#             ax4.bar(df['Date'], df['MACD_Histogram'], label='Histogram', color='gray', alpha=0.3)
#             ax4.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
#             ax4.set_ylabel('MACD', fontsize=10, fontweight='bold')
#             ax4.set_xlabel('Date', fontsize=10, fontweight='bold')
#             ax4.legend(loc='best', fontsize=8)
#             ax4.grid(True, alpha=0.3)
        
#         plt.tight_layout()
        
#         # Convert plot to base64 string
#         buffer = BytesIO()
#         plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
#         buffer.seek(0)
#         image_png = buffer.getvalue()
#         buffer.close()
#         plt.close()
        
#         graphic = base64.b64encode(image_png).decode()
#         return graphic
    
#     def create_candlestick_chart(self, df, ticker=''):
#         """Create candlestick chart for Indian markets"""
#         fig, ax = plt.subplots(figsize=(14, 6))
        
#         # Use last 60 days for better visibility
#         df_plot = df.tail(60).copy()
        
#         # Create candlestick chart
#         for idx, row in df_plot.iterrows():
#             date = row['Date']
#             open_price = row['Open']
#             close_price = row['Close']
#             high_price = row['High']
#             low_price = row['Low']
            
#             color = 'green' if close_price >= open_price else 'red'
            
#             # Draw high-low line
#             ax.plot([date, date], [low_price, high_price], color='black', linewidth=0.5)
            
#             # Draw open-close box
#             height = abs(close_price - open_price)
#             bottom = min(open_price, close_price)
#             ax.bar(date, height, bottom=bottom, color=color, alpha=0.8, width=0.6)
        
#         ax.set_xlabel('Date', fontsize=10, fontweight='bold')
#         ax.set_ylabel('Price (₹)', fontsize=10, fontweight='bold')
#         title = f'{ticker} - NSE Candlestick Chart (Last 60 Days)'
#         ax.set_title(title, fontsize=12, fontweight='bold')
#         ax.grid(True, alpha=0.3)
        
#         plt.xticks(rotation=45)
#         plt.tight_layout()
        
#         buffer = BytesIO()
#         plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
#         buffer.seek(0)
#         image_png = buffer.getvalue()
#         buffer.close()
#         plt.close()
        
#         graphic = base64.b64encode(image_png).decode()
#         return graphic

# # Initialize analyzer
# analyzer = StockAnalyzer()

# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/get_nifty50', methods=['GET'])
# def get_nifty50():
#     """Get Nifty 50 stocks with quick analysis"""
#     try:
#         stocks_data = []
#         for symbol, info in NIFTY_50.items():
#             # Generate quick data
#             df, stock_name = analyzer.generate_sample_data(symbol, days=30)
#             df = analyzer.calculate_technical_indicators(df)
            
#             latest = df.iloc[-1]
#             prev = df.iloc[-2]
            
#             change = latest['Close'] - prev['Close']
#             change_pct = (change / prev['Close']) * 100
            
#             # Determine signal
#             signal = 'NEUTRAL'
#             if pd.notna(latest['RSI']):
#                 if latest['RSI'] < 30:
#                     signal = 'BUY'
#                 elif latest['RSI'] > 70:
#                     signal = 'SELL'
            
#             stocks_data.append({
#                 'symbol': symbol,
#                 'name': info['name'],
#                 'sector': info['sector'],
#                 'price': round(latest['Close'], 2),
#                 'change': round(change, 2),
#                 'change_pct': round(change_pct, 2),
#                 'volume': int(latest['Volume']),
#                 'rsi': round(latest['RSI'], 2) if pd.notna(latest['RSI']) else None,
#                 'signal': signal
#             })
        
#         return jsonify({'success': True, 'stocks': stocks_data})
#     except Exception as e:
#         return jsonify({'success': False, 'error': str(e)})

# @app.route('/get_nifty100', methods=['GET'])
# def get_nifty100():
#     """Get all Nifty 100 stocks (Nifty 50 + Next 50)"""
#     try:
#         stocks_data = []
#         all_stocks = {**NIFTY_50, **NIFTY_NEXT_50}
        
#         for symbol, info in all_stocks.items():
#             # Generate quick data
#             df, stock_name = analyzer.generate_sample_data(symbol, days=30)
#             df = analyzer.calculate_technical_indicators(df)
            
#             latest = df.iloc[-1]
#             prev = df.iloc[-2]
            
#             change = latest['Close'] - prev['Close']
#             change_pct = (change / prev['Close']) * 100
            
#             # Determine signal
#             signal = 'NEUTRAL'
#             if pd.notna(latest['RSI']):
#                 if latest['RSI'] < 30:
#                     signal = 'BUY'
#                 elif latest['RSI'] > 70:
#                     signal = 'SELL'
            
#             stocks_data.append({
#                 'symbol': symbol,
#                 'name': info['name'],
#                 'sector': info['sector'],
#                 'price': round(latest['Close'], 2),
#                 'change': round(change, 2),
#                 'change_pct': round(change_pct, 2),
#                 'volume': int(latest['Volume']),
#                 'rsi': round(latest['RSI'], 2) if pd.notna(latest['RSI']) else None,
#                 'signal': signal
#             })
        
#         return jsonify({'success': True, 'stocks': stocks_data})
#     except Exception as e:
#         return jsonify({'success': False, 'error': str(e)})

# @app.route('/analyze_deep', methods=['POST'])
# def analyze_deep():
#     """Deep dive analysis with advanced charts and metrics"""
#     try:
#         from stock_analyzer_enhanced import EnhancedStockAnalyzer
        
#         data = request.json
#         ticker = data.get('ticker', 'RELIANCE').upper()
        
#         # Generate data
#         df, stock_name = analyzer.generate_sample_data(ticker, days=1260)  # 5 years
        
#         # Calculate all indicators
#         df = analyzer.calculate_technical_indicators(df)
        
#         # Enhanced analyzer
#         enhanced = EnhancedStockAnalyzer()
#         df = enhanced.calculate_advanced_indicators(df)
        
#         # Get predictions
#         predictions = analyzer.predict_prices(df, days=30)
        
#         # Calculate statistics
#         stats = analyzer.calculate_statistics(df)
        
#         # Generate trading signals
#         signals = analyzer.generate_trading_signals(df)
        
#         # Get fundamental data
#         fundamentals = {}
#         if ticker in INDIAN_STOCKS:
#             stock_info = INDIAN_STOCKS[ticker]
#             fundamentals = {
#                 'market_cap': stock_info.get('market_cap', 0),
#                 'pe_ratio': stock_info.get('pe_ratio', 0),
#                 'dividend_yield': stock_info.get('dividend_yield', 0),
#                 'beta': stock_info.get('beta', 1.0),
#                 'eps': stock_info.get('eps', 0),
#                 'sector': stock_info.get('sector', 'Unknown')
#             }
        
#         # Calculate risk metrics
#         risk_metrics = enhanced.calculate_risk_metrics(df)
        
#         # Calculate historical performance
#         historical_performance = enhanced.calculate_historical_performance(df)
        
#         # Calculate support and resistance
#         support_levels, resistance_levels = enhanced.calculate_support_resistance(df)
        
#         # Calculate Fibonacci levels
#         fibonacci_levels = enhanced.calculate_fibonacci_levels(df)
        
#         # Create all charts
#         price_chart = analyzer.create_price_chart(df, predictions, ticker)
#         candlestick_chart = analyzer.create_candlestick_chart(df, ticker)
#         heikin_ashi_chart = enhanced.create_heikin_ashi_chart(df, ticker)
#         volume_profile_chart = enhanced.create_volume_profile_chart(df, ticker)
#         returns_distribution_chart = enhanced.create_returns_distribution_chart(df, ticker)
#         advanced_technical_chart = enhanced.create_advanced_technical_chart(df, ticker)
        
#         # Prepare response
#         response = {
#             'success': True,
#             'ticker': ticker,
#             'stock_name': stock_name,
#             'market': 'NSE',
#             'currency': '₹',
#             'stats': stats,
#             'signals': signals,
#             'predictions': predictions.to_dict('records'),
#             'fundamentals': fundamentals,
#             'risk_metrics': risk_metrics,
#             'historical_performance': historical_performance,
#             'support_levels': support_levels,
#             'resistance_levels': resistance_levels,
#             'fibonacci_levels': fibonacci_levels,
#             'charts': {
#                 'price_chart': price_chart,
#                 'candlestick_chart': candlestick_chart,
#                 'heikin_ashi_chart': heikin_ashi_chart,
#                 'volume_profile_chart': volume_profile_chart,
#                 'returns_distribution_chart': returns_distribution_chart,
#                 'advanced_technical_chart': advanced_technical_chart
#             },
#             'latest_data': df.tail(10).to_dict('records')
#         }
        
#         return jsonify(response)
        
#     except Exception as e:
#         import traceback
#         return jsonify({'success': False, 'error': str(e), 'traceback': traceback.format_exc()})

# @app.route('/analyze', methods=['POST'])
# def analyze():
#     try:
#         data = request.json
#         ticker = data.get('ticker', 'RELIANCE').upper()
        
#         # Generate sample data for Indian markets
#         df, stock_name = analyzer.generate_sample_data(ticker, days=365)
        
#         # Calculate technical indicators
#         df = analyzer.calculate_technical_indicators(df)
        
#         # Get predictions
#         predictions = analyzer.predict_prices(df, days=30)
        
#         # Calculate statistics
#         stats = analyzer.calculate_statistics(df)
        
#         # Generate trading signals
#         signals = analyzer.generate_trading_signals(df)
        
#         # Create charts
#         price_chart = analyzer.create_price_chart(df, predictions, ticker)
#         candlestick_chart = analyzer.create_candlestick_chart(df, ticker)
        
#         # Prepare response
#         response = {
#             'success': True,
#             'ticker': ticker,
#             'stock_name': stock_name,
#             'market': 'NSE',
#             'currency': '₹',
#             'stats': stats,
#             'signals': signals,
#             'predictions': predictions.to_dict('records'),
#             'charts': {
#                 'price_chart': price_chart,
#                 'candlestick_chart': candlestick_chart
#             },
#             'latest_data': df.tail(10).to_dict('records')
#         }
        
#         return jsonify(response)
        
#     except Exception as e:
#         return jsonify({'success': False, 'error': str(e)})
# def analyze():
#     try:
#         data = request.json
#         ticker = data.get('ticker', 'RELIANCE').upper()
        
#         # Generate sample data for Indian markets
#         df, stock_name = analyzer.generate_sample_data(ticker, days=365)
        
#         # Calculate technical indicators
#         df = analyzer.calculate_technical_indicators(df)
        
#         # Get predictions
#         predictions = analyzer.predict_prices(df, days=30)
        
#         # Calculate statistics
#         stats = analyzer.calculate_statistics(df)
        
#         # Generate trading signals
#         signals = analyzer.generate_trading_signals(df)
        
#         # Create charts
#         price_chart = analyzer.create_price_chart(df, predictions, ticker)
#         candlestick_chart = analyzer.create_candlestick_chart(df, ticker)
        
#         # Prepare response
#         response = {
#             'success': True,
#             'ticker': ticker,
#             'stock_name': stock_name,
#             'market': 'NSE',
#             'currency': '₹',
#             'stats': stats,
#             'signals': signals,
#             'predictions': predictions.to_dict('records'),
#             'charts': {
#                 'price_chart': price_chart,
#                 'candlestick_chart': candlestick_chart
#             },
#             'latest_data': df.tail(10).to_dict('records')
#         }
        
#         return jsonify(response)
        
#     except Exception as e:
#         return jsonify({'success': False, 'error': str(e)})

# if __name__ == '__main__':
#     print("=" * 60)
#     print("🚀 Starting Stock Analysis Application...")
#     print("=" * 60)
#     print(f"\n📁 Working Directory: {os.getcwd()}")
#     print(f"📁 Script Directory: {BASE_DIR}")
#     print(f"📁 Templates Directory: {os.path.join(BASE_DIR, 'templates')}")
    
#     # Verify templates folder exists
#     templates_path = os.path.join(BASE_DIR, 'templates')
#     if os.path.exists(templates_path):
#         print(f"✓ Templates folder found")
#         index_path = os.path.join(templates_path, 'index.html')
#         if os.path.exists(index_path):
#             print(f"✓ index.html found")
#         else:
#             print(f"✗ ERROR: index.html not found in templates folder!")
#             print(f"  Please ensure index.html exists at: {index_path}")
#             exit(1)
#     else:
#         print(f"✗ ERROR: Templates folder not found!")
#         print(f"  Please create a 'templates' folder at: {templates_path}")
#         print(f"  And place index.html inside it.")
#         exit(1)
    
#     print("\n" + "=" * 60)
#     print("✅ All checks passed!")
#     print("🌐 Open your browser and go to: http://localhost:5000")
#     print("📊 Default stock: AAPL (change in the web interface)")
#     print("⌨️  Press Ctrl+C to stop the server")
#     print("=" * 60 + "\n")
    
#     app.run(debug=True, host='0.0.0.0', port=5000)
"""
Professional Stock Analysis Application for Indian Markets
Features: Technical Analysis, Predictions, Charts, and Professional Metrics
Supports: NSE, BSE stocks in Indian Rupees (₹)
"""

from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import base64
from io import BytesIO
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Initialize Flask with absolute paths
app = Flask(__name__, 
            template_folder=os.path.join(BASE_DIR, 'templates'),
            static_folder=os.path.join(BASE_DIR, 'static'))

# Indian Stock Market Configuration - Nifty 50 Stocks with Fundamentals
NIFTY_50 = {
    'RELIANCE': {'name': 'Reliance Industries', 'sector': 'Energy', 'base_price': 2850, 'volatility': 0.025, 
                 'market_cap': 1925000, 'pe_ratio': 28.5, 'dividend_yield': 0.35, 'beta': 1.15, 'eps': 100.2},
    'TCS': {'name': 'Tata Consultancy Services', 'sector': 'IT', 'base_price': 3950, 'volatility': 0.020,
            'market_cap': 1445000, 'pe_ratio': 29.8, 'dividend_yield': 1.45, 'beta': 0.85, 'eps': 132.5},
    'HDFCBANK': {'name': 'HDFC Bank', 'sector': 'Banking', 'base_price': 1650, 'volatility': 0.022,
                 'market_cap': 1285000, 'pe_ratio': 18.5, 'dividend_yield': 1.25, 'beta': 1.05, 'eps': 89.2},
    'INFY': {'name': 'Infosys', 'sector': 'IT', 'base_price': 1520, 'volatility': 0.023,
             'market_cap': 635000, 'pe_ratio': 24.3, 'dividend_yield': 2.15, 'beta': 0.92, 'eps': 62.5},
    'ICICIBANK': {'name': 'ICICI Bank', 'sector': 'Banking', 'base_price': 1150, 'volatility': 0.024,
                  'market_cap': 808000, 'pe_ratio': 16.8, 'dividend_yield': 1.05, 'beta': 1.18, 'eps': 68.4},
    'HINDUNILVR': {'name': 'Hindustan Unilever', 'sector': 'FMCG', 'base_price': 2420, 'volatility': 0.018,
                   'market_cap': 569000, 'pe_ratio': 58.5, 'dividend_yield': 1.85, 'beta': 0.68, 'eps': 41.4},
    'ITC': {'name': 'ITC Limited', 'sector': 'FMCG', 'base_price': 465, 'volatility': 0.020,
            'market_cap': 579000, 'pe_ratio': 28.2, 'dividend_yield': 4.25, 'beta': 0.75, 'eps': 16.5},
    'SBIN': {'name': 'State Bank of India', 'sector': 'Banking', 'base_price': 785, 'volatility': 0.028,
             'market_cap': 701000, 'pe_ratio': 12.5, 'dividend_yield': 1.85, 'beta': 1.32, 'eps': 62.8},
    'BHARTIARTL': {'name': 'Bharti Airtel', 'sector': 'Telecom', 'base_price': 1545, 'volatility': 0.025,
                   'market_cap': 926000, 'pe_ratio': 68.5, 'dividend_yield': 0.65, 'beta': 1.08, 'eps': 22.5},
    'BAJFINANCE': {'name': 'Bajaj Finance', 'sector': 'Finance', 'base_price': 7250, 'volatility': 0.030,
                   'market_cap': 448000, 'pe_ratio': 32.5, 'dividend_yield': 0.45, 'beta': 1.42, 'eps': 223.1},
    'LT': {'name': 'Larsen & Toubro', 'sector': 'Infrastructure', 'base_price': 3580, 'volatility': 0.026,
           'market_cap': 495000, 'pe_ratio': 35.8, 'dividend_yield': 0.85, 'beta': 1.15, 'eps': 100.0},
    'HCLTECH': {'name': 'HCL Technologies', 'sector': 'IT', 'base_price': 1285, 'volatility': 0.022,
                'market_cap': 349000, 'pe_ratio': 22.5, 'dividend_yield': 3.25, 'beta': 0.88, 'eps': 57.1},
    'ASIANPAINT': {'name': 'Asian Paints', 'sector': 'Paints', 'base_price': 2890, 'volatility': 0.021,
                   'market_cap': 277000, 'pe_ratio': 58.2, 'dividend_yield': 0.65, 'beta': 0.82, 'eps': 49.7},
    'WIPRO': {'name': 'Wipro', 'sector': 'IT', 'base_price': 485, 'volatility': 0.024,
              'market_cap': 265000, 'pe_ratio': 21.8, 'dividend_yield': 1.85, 'beta': 0.95, 'eps': 22.3},
    'MARUTI': {'name': 'Maruti Suzuki', 'sector': 'Auto', 'base_price': 12450, 'volatility': 0.027,
               'market_cap': 376000, 'pe_ratio': 28.5, 'dividend_yield': 0.95, 'beta': 1.22, 'eps': 437.0},
    'KOTAKBANK': {'name': 'Kotak Mahindra Bank', 'sector': 'Banking', 'base_price': 1785, 'volatility': 0.023,
                  'market_cap': 355000, 'pe_ratio': 17.2, 'dividend_yield': 0.45, 'beta': 1.08, 'eps': 103.8},
    'TITAN': {'name': 'Titan Company', 'sector': 'Consumer Goods', 'base_price': 3420, 'volatility': 0.026,
              'market_cap': 303000, 'pe_ratio': 88.5, 'dividend_yield': 0.35, 'beta': 0.95, 'eps': 38.6},
    'SUNPHARMA': {'name': 'Sun Pharma', 'sector': 'Pharma', 'base_price': 1685, 'volatility': 0.022,
                  'market_cap': 404000, 'pe_ratio': 38.5, 'dividend_yield': 0.45, 'beta': 0.85, 'eps': 43.8},
    'AXISBANK': {'name': 'Axis Bank', 'sector': 'Banking', 'base_price': 1095, 'volatility': 0.026,
                 'market_cap': 338000, 'pe_ratio': 14.5, 'dividend_yield': 0.85, 'beta': 1.25, 'eps': 75.5},
    'TATAMOTORS': {'name': 'Tata Motors', 'sector': 'Auto', 'base_price': 985, 'volatility': 0.032,
                   'market_cap': 362000, 'pe_ratio': 18.5, 'dividend_yield': 0.25, 'beta': 1.58, 'eps': 53.2},
    'TATASTEEL': {'name': 'Tata Steel', 'sector': 'Metals', 'base_price': 145, 'volatility': 0.030,
                  'market_cap': 178000, 'pe_ratio': 45.2, 'dividend_yield': 2.15, 'beta': 1.45, 'eps': 3.2},
    'NTPC': {'name': 'NTPC Limited', 'sector': 'Power', 'base_price': 385, 'volatility': 0.024,
             'market_cap': 374000, 'pe_ratio': 18.5, 'dividend_yield': 3.25, 'beta': 0.92, 'eps': 20.8},
    'POWERGRID': {'name': 'Power Grid Corp', 'sector': 'Power', 'base_price': 325, 'volatility': 0.020,
                  'market_cap': 305000, 'pe_ratio': 12.8, 'dividend_yield': 3.85, 'beta': 0.75, 'eps': 25.4},
    'ULTRACEMCO': {'name': 'UltraTech Cement', 'sector': 'Cement', 'base_price': 10250, 'volatility': 0.026,
                   'market_cap': 299000, 'pe_ratio': 48.5, 'dividend_yield': 0.55, 'beta': 1.12, 'eps': 211.3},
    'ADANIENT': {'name': 'Adani Enterprises', 'sector': 'Infrastructure', 'base_price': 2750, 'volatility': 0.035,
                 'market_cap': 318000, 'pe_ratio': 125.5, 'dividend_yield': 0.15, 'beta': 1.85, 'eps': 21.9},
    'ONGC': {'name': 'Oil & Natural Gas Corp', 'sector': 'Oil & Gas', 'base_price': 285, 'volatility': 0.028,
             'market_cap': 359000, 'pe_ratio': 8.5, 'dividend_yield': 5.25, 'beta': 1.22, 'eps': 33.5},
    'TECHM': {'name': 'Tech Mahindra', 'sector': 'IT', 'base_price': 1245, 'volatility': 0.025,
              'market_cap': 121000, 'pe_ratio': 28.5, 'dividend_yield': 2.45, 'beta': 1.05, 'eps': 43.7},
    'BAJAJFINSV': {'name': 'Bajaj Finserv', 'sector': 'Finance', 'base_price': 1685, 'volatility': 0.028,
                   'market_cap': 269000, 'pe_ratio': 18.2, 'dividend_yield': 0.85, 'beta': 1.35, 'eps': 92.6},
    'M&M': {'name': 'Mahindra & Mahindra', 'sector': 'Auto', 'base_price': 2850, 'volatility': 0.029,
            'market_cap': 353000, 'pe_ratio': 28.5, 'dividend_yield': 0.75, 'beta': 1.28, 'eps': 100.0},
    'DRREDDY': {'name': 'Dr Reddy\'s Labs', 'sector': 'Pharma', 'base_price': 1285, 'volatility': 0.024,
                'market_cap': 213000, 'pe_ratio': 22.5, 'dividend_yield': 0.85, 'beta': 0.78, 'eps': 57.1},
    'NESTLEIND': {'name': 'Nestle India', 'sector': 'FMCG', 'base_price': 2580, 'volatility': 0.019,
                  'market_cap': 249000, 'pe_ratio': 78.5, 'dividend_yield': 1.85, 'beta': 0.62, 'eps': 32.9},
    'COALINDIA': {'name': 'Coal India', 'sector': 'Mining', 'base_price': 425, 'volatility': 0.025,
                  'market_cap': 262000, 'pe_ratio': 8.2, 'dividend_yield': 4.85, 'beta': 0.88, 'eps': 51.8},
    'JSWSTEEL': {'name': 'JSW Steel', 'sector': 'Metals', 'base_price': 895, 'volatility': 0.029,
                 'market_cap': 216000, 'pe_ratio': 35.8, 'dividend_yield': 1.25, 'beta': 1.42, 'eps': 25.0},
    'HINDALCO': {'name': 'Hindalco Industries', 'sector': 'Metals', 'base_price': 645, 'volatility': 0.028,
                 'market_cap': 144000, 'pe_ratio': 18.5, 'dividend_yield': 1.85, 'beta': 1.38, 'eps': 34.9},
    'INDUSINDBK': {'name': 'IndusInd Bank', 'sector': 'Banking', 'base_price': 1385, 'volatility': 0.027,
                   'market_cap': 108000, 'pe_ratio': 12.8, 'dividend_yield': 1.15, 'beta': 1.45, 'eps': 108.2},
    'APOLLOHOSP': {'name': 'Apollo Hospitals', 'sector': 'Healthcare', 'base_price': 6450, 'volatility': 0.024,
                   'market_cap': 93000, 'pe_ratio': 88.5, 'dividend_yield': 0.15, 'beta': 0.82, 'eps': 72.9},
    'DIVISLAB': {'name': 'Divi\'s Laboratories', 'sector': 'Pharma', 'base_price': 3850, 'volatility': 0.023,
                 'market_cap': 102000, 'pe_ratio': 58.5, 'dividend_yield': 0.65, 'beta': 0.75, 'eps': 65.8},
    'ADANIPORTS': {'name': 'Adani Ports', 'sector': 'Infrastructure', 'base_price': 1285, 'volatility': 0.032,
                   'market_cap': 280000, 'pe_ratio': 48.5, 'dividend_yield': 0.85, 'beta': 1.55, 'eps': 26.5},
    'EICHERMOT': {'name': 'Eicher Motors', 'sector': 'Auto', 'base_price': 4850, 'volatility': 0.028,
                  'market_cap': 132000, 'pe_ratio': 38.5, 'dividend_yield': 0.75, 'beta': 1.22, 'eps': 126.0},
    'GRASIM': {'name': 'Grasim Industries', 'sector': 'Cement', 'base_price': 2450, 'volatility': 0.026,
               'market_cap': 163000, 'pe_ratio': 18.5, 'dividend_yield': 1.25, 'beta': 1.15, 'eps': 132.4},
    'CIPLA': {'name': 'Cipla', 'sector': 'Pharma', 'base_price': 1485, 'volatility': 0.023,
              'market_cap': 120000, 'pe_ratio': 28.5, 'dividend_yield': 1.15, 'beta': 0.82, 'eps': 52.1},
    'HEROMOTOCO': {'name': 'Hero MotoCorp', 'sector': 'Auto', 'base_price': 4750, 'volatility': 0.025,
                   'market_cap': 95000, 'pe_ratio': 28.5, 'dividend_yield': 2.15, 'beta': 1.08, 'eps': 166.7},
    'BRITANNIA': {'name': 'Britannia Industries', 'sector': 'FMCG', 'base_price': 5250, 'volatility': 0.021,
                  'market_cap': 126000, 'pe_ratio': 58.5, 'dividend_yield': 1.25, 'beta': 0.72, 'eps': 89.7},
    'SBILIFE': {'name': 'SBI Life Insurance', 'sector': 'Insurance', 'base_price': 1585, 'volatility': 0.024,
                'market_cap': 159000, 'pe_ratio': 68.5, 'dividend_yield': 0.45, 'beta': 0.95, 'eps': 23.1},
    'TATACONSUM': {'name': 'Tata Consumer Products', 'sector': 'FMCG', 'base_price': 985, 'volatility': 0.022,
                   'market_cap': 92000, 'pe_ratio': 78.5, 'dividend_yield': 1.15, 'beta': 0.78, 'eps': 12.5},
    'BPCL': {'name': 'Bharat Petroleum', 'sector': 'Oil & Gas', 'base_price': 595, 'volatility': 0.027,
             'market_cap': 129000, 'pe_ratio': 8.5, 'dividend_yield': 4.25, 'beta': 1.32, 'eps': 70.0},
    'SHRIRAMFIN': {'name': 'Shriram Finance', 'sector': 'Finance', 'base_price': 2850, 'volatility': 0.028,
                   'market_cap': 108000, 'pe_ratio': 12.5, 'dividend_yield': 1.85, 'beta': 1.28, 'eps': 228.0},
    'HDFCLIFE': {'name': 'HDFC Life Insurance', 'sector': 'Insurance', 'base_price': 685, 'volatility': 0.023,
                 'market_cap': 147000, 'pe_ratio': 78.5, 'dividend_yield': 0.65, 'beta': 0.92, 'eps': 8.7},
    'BAJAJ-AUTO': {'name': 'Bajaj Auto', 'sector': 'Auto', 'base_price': 9450, 'volatility': 0.026,
                   'market_cap': 273000, 'pe_ratio': 38.5, 'dividend_yield': 2.15, 'beta': 1.12, 'eps': 245.5},
    'LTIM': {'name': 'LTIMindtree', 'sector': 'IT', 'base_price': 5850, 'volatility': 0.024,
             'market_cap': 173000, 'pe_ratio': 38.5, 'dividend_yield': 1.85, 'beta': 0.95, 'eps': 151.9},
}

# Additional Nifty 100 stocks (50 more to make 100 total)
NIFTY_NEXT_50 = {
    'VEDL': {'name': 'Vedanta Limited', 'sector': 'Metals', 'base_price': 385, 'volatility': 0.035},
    'GODREJCP': {'name': 'Godrej Consumer Products', 'sector': 'FMCG', 'base_price': 1185, 'volatility': 0.022},
    'DABUR': {'name': 'Dabur India', 'sector': 'FMCG', 'base_price': 585, 'volatility': 0.020},
    'MARICO': {'name': 'Marico Limited', 'sector': 'FMCG', 'base_price': 625, 'volatility': 0.021},
    'DLF': {'name': 'DLF Limited', 'sector': 'Real Estate', 'base_price': 885, 'volatility': 0.030},
    'PIDILITIND': {'name': 'Pidilite Industries', 'sector': 'Chemicals', 'base_price': 2950, 'volatility': 0.022},
    'SIEMENS': {'name': 'Siemens India', 'sector': 'Industrial', 'base_price': 6850, 'volatility': 0.025},
    'AMBUJACEM': {'name': 'Ambuja Cements', 'sector': 'Cement', 'base_price': 585, 'volatility': 0.027},
    'BANKBARODA': {'name': 'Bank of Baroda', 'sector': 'Banking', 'base_price': 245, 'volatility': 0.029},
    'BOSCHLTD': {'name': 'Bosch Limited', 'sector': 'Auto Components', 'base_price': 32500, 'volatility': 0.024},
    'HAVELLS': {'name': 'Havells India', 'sector': 'Electricals', 'base_price': 1685, 'volatility': 0.023},
    'COLPAL': {'name': 'Colgate-Palmolive India', 'sector': 'FMCG', 'base_price': 2950, 'volatility': 0.019},
    'MCDOWELL-N': {'name': 'United Spirits', 'sector': 'Beverages', 'base_price': 1185, 'volatility': 0.024},
    'ADANIGREEN': {'name': 'Adani Green Energy', 'sector': 'Power', 'base_price': 1785, 'volatility': 0.040},
    'TORNTPHARM': {'name': 'Torrent Pharmaceuticals', 'sector': 'Pharma', 'base_price': 3250, 'volatility': 0.023},
    'INDIGO': {'name': 'InterGlobe Aviation', 'sector': 'Aviation', 'base_price': 3850, 'volatility': 0.032},
    'PNB': {'name': 'Punjab National Bank', 'sector': 'Banking', 'base_price': 125, 'volatility': 0.031},
    'TATAPOWER': {'name': 'Tata Power', 'sector': 'Power', 'base_price': 425, 'volatility': 0.028},
    'LUPIN': {'name': 'Lupin Limited', 'sector': 'Pharma', 'base_price': 1885, 'volatility': 0.025},
    'BIOCON': {'name': 'Biocon Limited', 'sector': 'Pharma', 'base_price': 325, 'volatility': 0.027},
    'SAIL': {'name': 'Steel Authority of India', 'sector': 'Metals', 'base_price': 125, 'volatility': 0.032},
    'MOTHERSON': {'name': 'Samvardhana Motherson', 'sector': 'Auto Components', 'base_price': 145, 'volatility': 0.028},
    'BANDHANBNK': {'name': 'Bandhan Bank', 'sector': 'Banking', 'base_price': 225, 'volatility': 0.030},
    'IDBI': {'name': 'IDBI Bank', 'sector': 'Banking', 'base_price': 85, 'volatility': 0.033},
    'JINDALSTEL': {'name': 'Jindal Steel & Power', 'sector': 'Metals', 'base_price': 925, 'volatility': 0.031},
    'LICHSGFIN': {'name': 'LIC Housing Finance', 'sector': 'Finance', 'base_price': 585, 'volatility': 0.026},
    'IRCTC': {'name': 'Indian Railway Catering', 'sector': 'Tourism', 'base_price': 885, 'volatility': 0.029},
    'PAGEIND': {'name': 'Page Industries', 'sector': 'Textiles', 'base_price': 42500, 'volatility': 0.026},
    'BERGEPAINT': {'name': 'Berger Paints', 'sector': 'Paints', 'base_price': 485, 'volatility': 0.022},
    'TRENT': {'name': 'Trent Limited', 'sector': 'Retail', 'base_price': 4850, 'volatility': 0.028},
    'ZOMATO': {'name': 'Zomato Limited', 'sector': 'Food Delivery', 'base_price': 225, 'volatility': 0.035},
    'PAYTM': {'name': 'Paytm', 'sector': 'Fintech', 'base_price': 885, 'volatility': 0.038},
    'NYKAA': {'name': 'Nykaa', 'sector': 'E-commerce', 'base_price': 185, 'volatility': 0.034},
    'DMART': {'name': 'Avenue Supermarts (DMart)', 'sector': 'Retail', 'base_price': 4250, 'volatility': 0.025},
    'POLICYBZR': {'name': 'PB Fintech (Policybazaar)', 'sector': 'Fintech', 'base_price': 1485, 'volatility': 0.036},
    'MUTHOOTFIN': {'name': 'Muthoot Finance', 'sector': 'Finance', 'base_price': 1685, 'volatility': 0.027},
    'CHOLAFIN': {'name': 'Cholamandalam Investment', 'sector': 'Finance', 'base_price': 1385, 'volatility': 0.026},
    'TVSMOTOR': {'name': 'TVS Motor Company', 'sector': 'Auto', 'base_price': 2450, 'volatility': 0.027},
    'CUMMINSIND': {'name': 'Cummins India', 'sector': 'Industrial', 'base_price': 3250, 'volatility': 0.024},
    'ESCORTS': {'name': 'Escorts Kubota', 'sector': 'Auto', 'base_price': 3850, 'volatility': 0.028},
    'ABBOTINDIA': {'name': 'Abbott India', 'sector': 'Pharma', 'base_price': 27500, 'volatility': 0.021},
    'AUROPHARMA': {'name': 'Aurobindo Pharma', 'sector': 'Pharma', 'base_price': 1285, 'volatility': 0.024},
    'SBICARD': {'name': 'SBI Cards', 'sector': 'Finance', 'base_price': 785, 'volatility': 0.028},
    'MPHASIS': {'name': 'Mphasis Limited', 'sector': 'IT', 'base_price': 2850, 'volatility': 0.025},
    'PERSISTENT': {'name': 'Persistent Systems', 'sector': 'IT', 'base_price': 5650, 'volatility': 0.027},
    'COFORGE': {'name': 'Coforge Limited', 'sector': 'IT', 'base_price': 6250, 'volatility': 0.026},
    'LTF': {'name': 'L&T Finance Holdings', 'sector': 'Finance', 'base_price': 145, 'volatility': 0.029},
    'RECLTD': {'name': 'REC Limited', 'sector': 'Finance', 'base_price': 485, 'volatility': 0.027},
    'PFC': {'name': 'Power Finance Corp', 'sector': 'Finance', 'base_price': 425, 'volatility': 0.026},
    'IPCALAB': {'name': 'IPCA Laboratories', 'sector': 'Pharma', 'base_price': 1485, 'volatility': 0.024},
}

# Combine all stocks
INDIAN_STOCKS = {**NIFTY_50, **NIFTY_NEXT_50}

class StockAnalyzer:
    def __init__(self):
        self.data = None
        self.currency = '₹'
        self.market = 'NSE'
        
    def generate_sample_data(self, ticker, days=365):
        """Generate realistic sample stock data for Indian markets"""
        ticker = ticker.upper()
        
        # Check if it's a known Indian stock
        if ticker in INDIAN_STOCKS:
            stock_info = INDIAN_STOCKS[ticker]
            base_price = stock_info['base_price']
            volatility = base_price * stock_info['volatility']
            stock_name = stock_info['name']
            sector = stock_info.get('sector', 'General')
        else:
            # Default for unknown tickers
            np.random.seed(hash(ticker) % 2**32)
            base_price = np.random.uniform(100, 5000)
            volatility = base_price * 0.025
            stock_name = ticker
            sector = 'Unknown'
        
        # Generate dates (excluding weekends for Indian markets)
        dates = []
        current_date = datetime.now()
        trading_days = 0
        day_count = 0
        
        while trading_days < days:
            check_date = current_date - timedelta(days=day_count)
            # Skip Saturdays (5) and Sundays (6)
            if check_date.weekday() < 5:
                dates.append(check_date)
                trading_days += 1
            day_count += 1
        
        dates = sorted(dates)
        
        # Generate realistic price data with Indian market characteristics
        np.random.seed(hash(ticker) % 2**32)
        trend = np.random.uniform(-0.0003, 0.0008)  # Slightly positive bias for Indian markets
        
        prices = [base_price]
        for i in range(1, len(dates)):
            # Indian market tends to have higher volatility
            change = np.random.normal(trend * base_price, volatility)
            new_price = max(prices[-1] + change, base_price * 0.3)  # Don't go below 30% of base
            prices.append(new_price)
        
        # Generate OHLC data
        df = pd.DataFrame({
            'Date': dates,
            'Open': prices,
            'High': [p * np.random.uniform(1.00, 1.04) for p in prices],
            'Low': [p * np.random.uniform(0.96, 1.00) for p in prices],
            'Close': [p * np.random.uniform(0.98, 1.02) for p in prices],
            'Volume': [np.random.randint(500000, 20000000) for _ in range(len(dates))]
        })
        
        df['High'] = df[['Open', 'Close', 'High']].max(axis=1)
        df['Low'] = df[['Open', 'Close', 'Low']].min(axis=1)
        
        return df, stock_name
    
    def calculate_technical_indicators(self, df):
        """Calculate comprehensive technical indicators"""
        # Make a copy to avoid modifying original
        df = df.copy()
        
        # Simple Moving Averages
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        df['SMA_200'] = df['Close'].rolling(window=200).mean()
        
        # Exponential Moving Averages
        df['EMA_12'] = df['Close'].ewm(span=12, adjust=False).mean()
        df['EMA_26'] = df['Close'].ewm(span=26, adjust=False).mean()
        
        # MACD
        df['MACD'] = df['EMA_12'] - df['EMA_26']
        df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
        df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
        
        # RSI (Relative Strength Index)
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        # Bollinger Bands
        df['BB_Middle'] = df['Close'].rolling(window=20).mean()
        bb_std = df['Close'].rolling(window=20).std()
        df['BB_Upper'] = df['BB_Middle'] + (bb_std * 2)
        df['BB_Lower'] = df['BB_Middle'] - (bb_std * 2)
        
        # ATR (Average True Range)
        high_low = df['High'] - df['Low']
        high_close = np.abs(df['High'] - df['Close'].shift())
        low_close = np.abs(df['Low'] - df['Close'].shift())
        ranges = pd.concat([high_low, high_close, low_close], axis=1)
        true_range = ranges.max(axis=1)
        df['ATR'] = true_range.rolling(14).mean()
        
        # Stochastic Oscillator
        low_14 = df['Low'].rolling(window=14).min()
        high_14 = df['High'].rolling(window=14).max()
        df['Stochastic_%K'] = 100 * ((df['Close'] - low_14) / (high_14 - low_14))
        df['Stochastic_%D'] = df['Stochastic_%K'].rolling(window=3).mean()
        
        # On-Balance Volume (OBV)
        df['OBV'] = (np.sign(df['Close'].diff()) * df['Volume']).fillna(0).cumsum()
        
        # Volume Moving Average
        df['Volume_SMA_20'] = df['Volume'].rolling(window=20).mean()
        
        return df
    
    def predict_prices(self, df, days=30):
        """Simple prediction using linear regression and moving averages"""
        # Use last 60 days for prediction
        recent_data = df.tail(60).copy()
        
        # Linear regression on closing prices
        X = np.arange(len(recent_data)).reshape(-1, 1)
        y = recent_data['Close'].values
        
        # Simple linear regression
        X_mean = X.mean()
        y_mean = y.mean()
        
        numerator = ((X - X_mean) * (y - y_mean)).sum()
        denominator = ((X - X_mean) ** 2).sum()
        slope = numerator / denominator
        intercept = y_mean - slope * X_mean
        
        # Generate predictions
        future_X = np.arange(len(recent_data), len(recent_data) + days).reshape(-1, 1)
        predictions = slope * future_X + intercept
        
        # Add some variance based on historical volatility
        volatility = recent_data['Close'].std()
        
        # Create prediction dataframe
        last_date = df['Date'].iloc[-1]
        future_dates = pd.date_range(start=last_date + timedelta(days=1), periods=days, freq='D')
        
        pred_df = pd.DataFrame({
            'Date': future_dates,
            'Predicted_Price': predictions.flatten(),
            'Upper_Bound': predictions.flatten() + (1.96 * volatility),
            'Lower_Bound': predictions.flatten() - (1.96 * volatility)
        })
        
        return pred_df
    
    def calculate_statistics(self, df):
        """Calculate comprehensive statistical metrics"""
        current_price = df['Close'].iloc[-1]
        prev_price = df['Close'].iloc[-2]
        
        # Returns
        daily_returns = df['Close'].pct_change()
        
        stats = {
            'current_price': round(current_price, 2),
            'daily_change': round(current_price - prev_price, 2),
            'daily_change_pct': round(((current_price - prev_price) / prev_price) * 100, 2),
            'open': round(df['Open'].iloc[-1], 2),
            'high': round(df['High'].iloc[-1], 2),
            'low': round(df['Low'].iloc[-1], 2),
            'volume': int(df['Volume'].iloc[-1]),
            
            # Moving averages
            'sma_20': round(df['SMA_20'].iloc[-1], 2) if pd.notna(df['SMA_20'].iloc[-1]) else None,
            'sma_50': round(df['SMA_50'].iloc[-1], 2) if pd.notna(df['SMA_50'].iloc[-1]) else None,
            'sma_200': round(df['SMA_200'].iloc[-1], 2) if pd.notna(df['SMA_200'].iloc[-1]) else None,
            
            # Technical indicators
            'rsi': round(df['RSI'].iloc[-1], 2) if pd.notna(df['RSI'].iloc[-1]) else None,
            'macd': round(df['MACD'].iloc[-1], 2) if pd.notna(df['MACD'].iloc[-1]) else None,
            'macd_signal': round(df['MACD_Signal'].iloc[-1], 2) if pd.notna(df['MACD_Signal'].iloc[-1]) else None,
            
            # Bollinger Bands
            'bb_upper': round(df['BB_Upper'].iloc[-1], 2) if pd.notna(df['BB_Upper'].iloc[-1]) else None,
            'bb_middle': round(df['BB_Middle'].iloc[-1], 2) if pd.notna(df['BB_Middle'].iloc[-1]) else None,
            'bb_lower': round(df['BB_Lower'].iloc[-1], 2) if pd.notna(df['BB_Lower'].iloc[-1]) else None,
            
            # Volatility
            'volatility': round(daily_returns.std() * np.sqrt(252) * 100, 2),  # Annualized
            'atr': round(df['ATR'].iloc[-1], 2) if pd.notna(df['ATR'].iloc[-1]) else None,
            
            # Performance metrics
            'week_change': round(((df['Close'].iloc[-1] / df['Close'].iloc[-5]) - 1) * 100, 2) if len(df) >= 5 else None,
            'month_change': round(((df['Close'].iloc[-1] / df['Close'].iloc[-20]) - 1) * 100, 2) if len(df) >= 20 else None,
            'year_change': round(((df['Close'].iloc[-1] / df['Close'].iloc[-252]) - 1) * 100, 2) if len(df) >= 252 else None,
            
            # Range
            '52_week_high': round(df['High'].tail(252).max(), 2) if len(df) >= 252 else round(df['High'].max(), 2),
            '52_week_low': round(df['Low'].tail(252).min(), 2) if len(df) >= 252 else round(df['Low'].min(), 2),
            
            # Volume
            'avg_volume': int(df['Volume'].tail(20).mean()),
        }
        
        return stats
    
    def generate_trading_signals(self, df):
        """Generate trading signals based on technical indicators"""
        signals = []
        
        latest = df.iloc[-1]
        
        # RSI signals
        if pd.notna(latest['RSI']):
            if latest['RSI'] < 30:
                signals.append({'type': 'BUY', 'indicator': 'RSI', 'value': round(latest['RSI'], 2), 'reason': 'Oversold condition'})
            elif latest['RSI'] > 70:
                signals.append({'type': 'SELL', 'indicator': 'RSI', 'value': round(latest['RSI'], 2), 'reason': 'Overbought condition'})
        
        # MACD signals
        if pd.notna(latest['MACD']) and pd.notna(latest['MACD_Signal']):
            if latest['MACD'] > latest['MACD_Signal'] and df['MACD'].iloc[-2] <= df['MACD_Signal'].iloc[-2]:
                signals.append({'type': 'BUY', 'indicator': 'MACD', 'value': 'Bullish crossover', 'reason': 'MACD crossed above signal line'})
            elif latest['MACD'] < latest['MACD_Signal'] and df['MACD'].iloc[-2] >= df['MACD_Signal'].iloc[-2]:
                signals.append({'type': 'SELL', 'indicator': 'MACD', 'value': 'Bearish crossover', 'reason': 'MACD crossed below signal line'})
        
        # Moving Average signals
        if pd.notna(latest['SMA_20']) and pd.notna(latest['SMA_50']):
            if latest['Close'] > latest['SMA_20'] > latest['SMA_50']:
                signals.append({'type': 'BUY', 'indicator': 'MA', 'value': 'Bullish trend', 'reason': 'Price above both 20 and 50 SMA'})
            elif latest['Close'] < latest['SMA_20'] < latest['SMA_50']:
                signals.append({'type': 'SELL', 'indicator': 'MA', 'value': 'Bearish trend', 'reason': 'Price below both 20 and 50 SMA'})
        
        # Bollinger Bands signals
        if pd.notna(latest['BB_Upper']) and pd.notna(latest['BB_Lower']):
            if latest['Close'] < latest['BB_Lower']:
                signals.append({'type': 'BUY', 'indicator': 'BB', 'value': 'Below lower band', 'reason': 'Price below lower Bollinger Band'})
            elif latest['Close'] > latest['BB_Upper']:
                signals.append({'type': 'SELL', 'indicator': 'BB', 'value': 'Above upper band', 'reason': 'Price above upper Bollinger Band'})
        
        return signals
    
    def create_price_chart(self, df, predictions=None, ticker=''):
        """Create comprehensive price chart with indicators for Indian markets"""
        fig, axes = plt.subplots(4, 1, figsize=(14, 12), gridspec_kw={'height_ratios': [3, 1, 1, 1]})
        
        # Plot 1: Price and Moving Averages
        ax1 = axes[0]
        ax1.plot(df['Date'], df['Close'], label='Close Price', color='#2E86AB', linewidth=2)
        
        if 'SMA_20' in df.columns:
            ax1.plot(df['Date'], df['SMA_20'], label='SMA 20', color='#A23B72', alpha=0.7)
        if 'SMA_50' in df.columns:
            ax1.plot(df['Date'], df['SMA_50'], label='SMA 50', color='#F18F01', alpha=0.7)
        if 'SMA_200' in df.columns:
            ax1.plot(df['Date'], df['SMA_200'], label='SMA 200', color='#C73E1D', alpha=0.7)
        
        # Bollinger Bands
        if 'BB_Upper' in df.columns:
            ax1.fill_between(df['Date'], df['BB_Lower'], df['BB_Upper'], alpha=0.1, color='gray', label='Bollinger Bands')
            ax1.plot(df['Date'], df['BB_Upper'], color='gray', alpha=0.3, linestyle='--', linewidth=1)
            ax1.plot(df['Date'], df['BB_Lower'], color='gray', alpha=0.3, linestyle='--', linewidth=1)
        
        # Add predictions if available
        if predictions is not None:
            ax1.plot(predictions['Date'], predictions['Predicted_Price'], 
                    label='Predicted Price', color='#06D6A0', linestyle='--', linewidth=2)
            ax1.fill_between(predictions['Date'], predictions['Lower_Bound'], predictions['Upper_Bound'], 
                            alpha=0.2, color='#06D6A0', label='Prediction Range')
        
        ax1.set_ylabel('Price (₹)', fontsize=10, fontweight='bold')
        title = f'{ticker} - NSE Stock Price Analysis with Technical Indicators'
        ax1.set_title(title, fontsize=12, fontweight='bold')
        ax1.legend(loc='best', fontsize=8)
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Volume
        ax2 = axes[1]
        colors = ['green' if df['Close'].iloc[i] >= df['Open'].iloc[i] else 'red' 
                 for i in range(len(df))]
        ax2.bar(df['Date'], df['Volume'], color=colors, alpha=0.6)
        if 'Volume_SMA_20' in df.columns:
            ax2.plot(df['Date'], df['Volume_SMA_20'], color='blue', linewidth=1.5, label='Volume MA 20')
        ax2.set_ylabel('Volume (Shares)', fontsize=10, fontweight='bold')
        ax2.legend(loc='best', fontsize=8)
        ax2.grid(True, alpha=0.3)
        
        # Format volume axis
        ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x/100000)}L' if x >= 100000 else f'{int(x/1000)}K'))
        
        # Plot 3: RSI
        ax3 = axes[2]
        if 'RSI' in df.columns:
            ax3.plot(df['Date'], df['RSI'], color='purple', linewidth=1.5)
            ax3.axhline(y=70, color='r', linestyle='--', alpha=0.5, label='Overbought (70)')
            ax3.axhline(y=30, color='g', linestyle='--', alpha=0.5, label='Oversold (30)')
            ax3.fill_between(df['Date'], 30, 70, alpha=0.1, color='gray')
            ax3.set_ylabel('RSI', fontsize=10, fontweight='bold')
            ax3.set_ylim(0, 100)
            ax3.legend(loc='best', fontsize=8)
            ax3.grid(True, alpha=0.3)
        
        # Plot 4: MACD
        ax4 = axes[3]
        if 'MACD' in df.columns:
            ax4.plot(df['Date'], df['MACD'], label='MACD', color='blue', linewidth=1.5)
            ax4.plot(df['Date'], df['MACD_Signal'], label='Signal', color='red', linewidth=1.5)
            ax4.bar(df['Date'], df['MACD_Histogram'], label='Histogram', color='gray', alpha=0.3)
            ax4.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
            ax4.set_ylabel('MACD', fontsize=10, fontweight='bold')
            ax4.set_xlabel('Date', fontsize=10, fontweight='bold')
            ax4.legend(loc='best', fontsize=8)
            ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Convert plot to base64 string
        buffer = BytesIO()
        plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
        buffer.seek(0)
        image_png = buffer.getvalue()
        buffer.close()
        plt.close()
        
        graphic = base64.b64encode(image_png).decode()
        return graphic
    
    def create_candlestick_chart(self, df, ticker=''):
        """Create candlestick chart for Indian markets"""
        fig, ax = plt.subplots(figsize=(14, 6))
        
        # Use last 60 days for better visibility
        df_plot = df.tail(60).copy()
        
        # Create candlestick chart
        for idx, row in df_plot.iterrows():
            date = row['Date']
            open_price = row['Open']
            close_price = row['Close']
            high_price = row['High']
            low_price = row['Low']
            
            color = 'green' if close_price >= open_price else 'red'
            
            # Draw high-low line
            ax.plot([date, date], [low_price, high_price], color='black', linewidth=0.5)
            
            # Draw open-close box
            height = abs(close_price - open_price)
            bottom = min(open_price, close_price)
            ax.bar(date, height, bottom=bottom, color=color, alpha=0.8, width=0.6)
        
        ax.set_xlabel('Date', fontsize=10, fontweight='bold')
        ax.set_ylabel('Price (₹)', fontsize=10, fontweight='bold')
        title = f'{ticker} - NSE Candlestick Chart (Last 60 Days)'
        ax.set_title(title, fontsize=12, fontweight='bold')
        ax.grid(True, alpha=0.3)
        
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        buffer = BytesIO()
        plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
        buffer.seek(0)
        image_png = buffer.getvalue()
        buffer.close()
        plt.close()
        
        graphic = base64.b64encode(image_png).decode()
        return graphic

# Initialize analyzer
analyzer = StockAnalyzer()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_nifty50', methods=['GET'])
def get_nifty50():
    """Get Nifty 50 stocks with quick analysis"""
    try:
        stocks_data = []
        for symbol, info in NIFTY_50.items():
            # Generate quick data
            df, stock_name = analyzer.generate_sample_data(symbol, days=30)
            df = analyzer.calculate_technical_indicators(df)
            
            latest = df.iloc[-1]
            prev = df.iloc[-2]
            
            change = latest['Close'] - prev['Close']
            change_pct = (change / prev['Close']) * 100
            
            # Determine signal
            signal = 'NEUTRAL'
            if pd.notna(latest['RSI']):
                if latest['RSI'] < 30:
                    signal = 'BUY'
                elif latest['RSI'] > 70:
                    signal = 'SELL'
            
            stocks_data.append({
                'symbol': symbol,
                'name': info['name'],
                'sector': info['sector'],
                'price': round(latest['Close'], 2),
                'change': round(change, 2),
                'change_pct': round(change_pct, 2),
                'volume': int(latest['Volume']),
                'rsi': round(latest['RSI'], 2) if pd.notna(latest['RSI']) else None,
                'signal': signal
            })
        
        return jsonify({'success': True, 'stocks': stocks_data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/get_nifty100', methods=['GET'])
def get_nifty100():
    """Get all Nifty 100 stocks (Nifty 50 + Next 50)"""
    try:
        stocks_data = []
        all_stocks = {**NIFTY_50, **NIFTY_NEXT_50}
        
        for symbol, info in all_stocks.items():
            # Generate quick data
            df, stock_name = analyzer.generate_sample_data(symbol, days=30)
            df = analyzer.calculate_technical_indicators(df)
            
            latest = df.iloc[-1]
            prev = df.iloc[-2]
            
            change = latest['Close'] - prev['Close']
            change_pct = (change / prev['Close']) * 100
            
            # Determine signal
            signal = 'NEUTRAL'
            if pd.notna(latest['RSI']):
                if latest['RSI'] < 30:
                    signal = 'BUY'
                elif latest['RSI'] > 70:
                    signal = 'SELL'
            
            stocks_data.append({
                'symbol': symbol,
                'name': info['name'],
                'sector': info['sector'],
                'price': round(latest['Close'], 2),
                'change': round(change, 2),
                'change_pct': round(change_pct, 2),
                'volume': int(latest['Volume']),
                'rsi': round(latest['RSI'], 2) if pd.notna(latest['RSI']) else None,
                'signal': signal
            })
        
        return jsonify({'success': True, 'stocks': stocks_data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/institutional_analysis', methods=['POST'])
def institutional_analysis():
    """
    Professional institutional-grade analysis
    Like mutual funds and hedge funds analyze stocks
    """
    try:
        from institutional_analyzer import InstitutionalAnalyzer
        
        data = request.json
        ticker = data.get('ticker', 'RELIANCE').upper()
        
        # Generate data
        df, stock_name = analyzer.generate_sample_data(ticker, days=365)
        df = analyzer.calculate_technical_indicators(df)
        
        # Get stock info
        stock_info = {}
        if ticker in INDIAN_STOCKS:
            stock_info = INDIAN_STOCKS[ticker].copy()
        else:
            # Default values for unknown stocks
            stock_info = {
                'name': ticker,
                'sector': 'Unknown',
                'market_cap': 100000,
                'pe_ratio': 20,
                'dividend_yield': 1.0,
                'beta': 1.0,
                'eps': 50
            }
        
        # Initialize institutional analyzer
        inst_analyzer = InstitutionalAnalyzer()
        
        # 1. Fundamental Screening (A, B, C, D, F ratings)
        screening = inst_analyzer.fundamental_screening(ticker, stock_info, df)
        
        # 2. Balance Sheet Analysis
        balance_sheet = inst_analyzer.balance_sheet_analysis(stock_info)
        
        # 3. Cash Flow Analysis
        cash_flow = inst_analyzer.cash_flow_analysis(stock_info, df)
        
        # 4. Competitive Advantage (Moat)
        moat = inst_analyzer.competitive_advantage_analysis(stock_info, stock_info.get('sector', 'General'))
        
        # 5. Relative Strength vs Sector/Market
        relative_strength = inst_analyzer.relative_strength_analysis(df, stock_info.get('sector', 'General'))
        
        # 6. Management Quality
        management = inst_analyzer.management_quality_score(stock_info)
        
        # 7. Earnings Quality
        earnings_quality = inst_analyzer.earnings_quality_analysis(stock_info)
        
        # 8. Final Institutional Recommendation
        recommendation = inst_analyzer.institutional_recommendation(
            screening, moat, management, earnings_quality
        )
        
        # Prepare response
        response = {
            'success': True,
            'ticker': ticker,
            'stock_name': stock_name,
            'sector': stock_info.get('sector', 'Unknown'),
            'market': 'NSE',
            'currency': '₹',
            
            # Institutional Analysis Results
            'screening': screening,
            'balance_sheet': balance_sheet,
            'cash_flow': cash_flow,
            'moat_analysis': moat,
            'relative_strength': relative_strength,
            'management_quality': management,
            'earnings_quality': earnings_quality,
            'recommendation': recommendation,
            
            # Basic stats for reference
            'current_price': round(df['Close'].iloc[-1], 2),
            'market_cap': stock_info.get('market_cap', 0)
        }
        
        return jsonify(response)
        
    except Exception as e:
        import traceback
        return jsonify({'success': False, 'error': str(e), 'traceback': traceback.format_exc()})

@app.route('/analyze_deep', methods=['POST'])
def analyze_deep():
    """Deep dive analysis with advanced charts and metrics"""
    try:
        from stock_analyzer_enhanced import EnhancedStockAnalyzer
        
        data = request.json
        ticker = data.get('ticker', 'RELIANCE').upper()
        
        # Generate data
        df, stock_name = analyzer.generate_sample_data(ticker, days=1260)  # 5 years
        
        # Calculate all indicators
        df = analyzer.calculate_technical_indicators(df)
        
        # Enhanced analyzer
        enhanced = EnhancedStockAnalyzer()
        df = enhanced.calculate_advanced_indicators(df)
        
        # Get predictions
        predictions = analyzer.predict_prices(df, days=30)
        
        # Calculate statistics
        stats = analyzer.calculate_statistics(df)
        
        # Generate trading signals
        signals = analyzer.generate_trading_signals(df)
        
        # Get fundamental data
        fundamentals = {}
        if ticker in INDIAN_STOCKS:
            stock_info = INDIAN_STOCKS[ticker]
            fundamentals = {
                'market_cap': stock_info.get('market_cap', 0),
                'pe_ratio': stock_info.get('pe_ratio', 0),
                'dividend_yield': stock_info.get('dividend_yield', 0),
                'beta': stock_info.get('beta', 1.0),
                'eps': stock_info.get('eps', 0),
                'sector': stock_info.get('sector', 'Unknown')
            }
        
        # Calculate risk metrics
        risk_metrics = enhanced.calculate_risk_metrics(df)
        
        # Calculate historical performance
        historical_performance = enhanced.calculate_historical_performance(df)
        
        # Calculate support and resistance
        support_levels, resistance_levels = enhanced.calculate_support_resistance(df)
        
        # Calculate Fibonacci levels
        fibonacci_levels = enhanced.calculate_fibonacci_levels(df)
        
        # Create all charts
        price_chart = analyzer.create_price_chart(df, predictions, ticker)
        candlestick_chart = analyzer.create_candlestick_chart(df, ticker)
        heikin_ashi_chart = enhanced.create_heikin_ashi_chart(df, ticker)
        volume_profile_chart = enhanced.create_volume_profile_chart(df, ticker)
        returns_distribution_chart = enhanced.create_returns_distribution_chart(df, ticker)
        advanced_technical_chart = enhanced.create_advanced_technical_chart(df, ticker)
        
        # Prepare response
        response = {
            'success': True,
            'ticker': ticker,
            'stock_name': stock_name,
            'market': 'NSE',
            'currency': '₹',
            'stats': stats,
            'signals': signals,
            'predictions': predictions.to_dict('records'),
            'fundamentals': fundamentals,
            'risk_metrics': risk_metrics,
            'historical_performance': historical_performance,
            'support_levels': support_levels,
            'resistance_levels': resistance_levels,
            'fibonacci_levels': fibonacci_levels,
            'charts': {
                'price_chart': price_chart,
                'candlestick_chart': candlestick_chart,
                'heikin_ashi_chart': heikin_ashi_chart,
                'volume_profile_chart': volume_profile_chart,
                'returns_distribution_chart': returns_distribution_chart,
                'advanced_technical_chart': advanced_technical_chart
            },
            'latest_data': df.tail(10).to_dict('records')
        }
        
        return jsonify(response)
        
    except Exception as e:
        import traceback
        return jsonify({'success': False, 'error': str(e), 'traceback': traceback.format_exc()})

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.json
        ticker = data.get('ticker', 'RELIANCE').upper()
        
        # Generate sample data for Indian markets
        df, stock_name = analyzer.generate_sample_data(ticker, days=365)
        
        # Calculate technical indicators
        df = analyzer.calculate_technical_indicators(df)
        
        # Get predictions
        predictions = analyzer.predict_prices(df, days=30)
        
        # Calculate statistics
        stats = analyzer.calculate_statistics(df)
        
        # Generate trading signals
        signals = analyzer.generate_trading_signals(df)
        
        # Create charts
        price_chart = analyzer.create_price_chart(df, predictions, ticker)
        candlestick_chart = analyzer.create_candlestick_chart(df, ticker)
        
        # Prepare response
        response = {
            'success': True,
            'ticker': ticker,
            'stock_name': stock_name,
            'market': 'NSE',
            'currency': '₹',
            'stats': stats,
            'signals': signals,
            'predictions': predictions.to_dict('records'),
            'charts': {
                'price_chart': price_chart,
                'candlestick_chart': candlestick_chart
            },
            'latest_data': df.tail(10).to_dict('records')
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})
def analyze():
    try:
        data = request.json
        ticker = data.get('ticker', 'RELIANCE').upper()
        
        # Generate sample data for Indian markets
        df, stock_name = analyzer.generate_sample_data(ticker, days=365)
        
        # Calculate technical indicators
        df = analyzer.calculate_technical_indicators(df)
        
        # Get predictions
        predictions = analyzer.predict_prices(df, days=30)
        
        # Calculate statistics
        stats = analyzer.calculate_statistics(df)
        
        # Generate trading signals
        signals = analyzer.generate_trading_signals(df)
        
        # Create charts
        price_chart = analyzer.create_price_chart(df, predictions, ticker)
        candlestick_chart = analyzer.create_candlestick_chart(df, ticker)
        
        # Prepare response
        response = {
            'success': True,
            'ticker': ticker,
            'stock_name': stock_name,
            'market': 'NSE',
            'currency': '₹',
            'stats': stats,
            'signals': signals,
            'predictions': predictions.to_dict('records'),
            'charts': {
                'price_chart': price_chart,
                'candlestick_chart': candlestick_chart
            },
            'latest_data': df.tail(10).to_dict('records')
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Starting Stock Analysis Application...")
    print("=" * 60)
    print(f"\n📁 Working Directory: {os.getcwd()}")
    print(f"📁 Script Directory: {BASE_DIR}")
    print(f"📁 Templates Directory: {os.path.join(BASE_DIR, 'templates')}")
    
    # Verify templates folder exists
    templates_path = os.path.join(BASE_DIR, 'templates')
    if os.path.exists(templates_path):
        print(f"✓ Templates folder found")
        index_path = os.path.join(templates_path, 'index.html')
        if os.path.exists(index_path):
            print(f"✓ index.html found")
        else:
            print(f"✗ ERROR: index.html not found in templates folder!")
            print(f"  Please ensure index.html exists at: {index_path}")
            exit(1)
    else:
        print(f"✗ ERROR: Templates folder not found!")
        print(f"  Please create a 'templates' folder at: {templates_path}")
        print(f"  And place index.html inside it.")
        exit(1)
    
    print("\n" + "=" * 60)
    print("✅ All checks passed!")
    print("🌐 Open your browser and go to: http://localhost:5000")
    print("📊 Default stock: AAPL (change in the web interface)")
    print("⌨️  Press Ctrl+C to stop the server")
    print("=" * 60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)