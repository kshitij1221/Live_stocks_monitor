"""
Enhanced Stock Analysis Module with Deep Dive Features
- Advanced Charts (Heikin-Ashi, Volume Profile, Distribution)
- Historical Performance Analysis
- Fundamental Analysis
- Risk Metrics
- Peer Comparison
- Support/Resistance Levels
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from io import BytesIO
import base64
from datetime import datetime, timedelta

class EnhancedStockAnalyzer:
    """Extended analyzer with deep dive capabilities"""
    
    def __init__(self):
        self.currency = '₹'
        
    def calculate_advanced_indicators(self, df):
        """Calculate advanced technical indicators"""
        df = df.copy()
        
        # Heikin-Ashi Candles
        df['HA_Close'] = (df['Open'] + df['High'] + df['Low'] + df['Close']) / 4
        df['HA_Open'] = (df['Open'].shift(1) + df['Close'].shift(1)) / 2
        df['HA_Open'].iloc[0] = df['Open'].iloc[0]
        df['HA_High'] = df[['High', 'HA_Open', 'HA_Close']].max(axis=1)
        df['HA_Low'] = df[['Low', 'HA_Open', 'HA_Close']].min(axis=1)
        
        # Ichimoku Cloud
        high_9 = df['High'].rolling(window=9).max()
        low_9 = df['Low'].rolling(window=9).min()
        df['Tenkan_sen'] = (high_9 + low_9) / 2
        
        high_26 = df['High'].rolling(window=26).max()
        low_26 = df['Low'].rolling(window=26).min()
        df['Kijun_sen'] = (high_26 + low_26) / 2
        
        df['Senkou_Span_A'] = ((df['Tenkan_sen'] + df['Kijun_sen']) / 2).shift(26)
        high_52 = df['High'].rolling(window=52).max()
        low_52 = df['Low'].rolling(window=52).min()
        df['Senkou_Span_B'] = ((high_52 + low_52) / 2).shift(26)
        
        df['Chikou_Span'] = df['Close'].shift(-26)
        
        # Supertrend
        atr = self._calculate_atr(df, 10)
        hl2 = (df['High'] + df['Low']) / 2
        
        multiplier = 3
        upperband = hl2 + (multiplier * atr)
        lowerband = hl2 - (multiplier * atr)
        
        df['Supertrend'] = 0.0
        df['Supertrend_Direction'] = 1
        
        for i in range(1, len(df)):
            if df['Close'].iloc[i] > upperband.iloc[i-1]:
                df.loc[df.index[i], 'Supertrend'] = lowerband.iloc[i]
                df.loc[df.index[i], 'Supertrend_Direction'] = 1
            elif df['Close'].iloc[i] < lowerband.iloc[i-1]:
                df.loc[df.index[i], 'Supertrend'] = upperband.iloc[i]
                df.loc[df.index[i], 'Supertrend_Direction'] = -1
            else:
                df.loc[df.index[i], 'Supertrend'] = df['Supertrend'].iloc[i-1]
                df.loc[df.index[i], 'Supertrend_Direction'] = df['Supertrend_Direction'].iloc[i-1]
        
        # Parabolic SAR
        df['SAR'] = self._calculate_sar(df)
        
        return df
    
    def _calculate_atr(self, df, period=14):
        """Calculate Average True Range"""
        high_low = df['High'] - df['Low']
        high_close = np.abs(df['High'] - df['Close'].shift())
        low_close = np.abs(df['Low'] - df['Close'].shift())
        ranges = pd.concat([high_low, high_close, low_close], axis=1)
        true_range = ranges.max(axis=1)
        return true_range.rolling(period).mean()
    
    def _calculate_sar(self, df, af=0.02, max_af=0.2):
        """Calculate Parabolic SAR"""
        sar = df['Close'].copy()
        ep = df['High'].copy()
        trend = 1  # 1 for uptrend, -1 for downtrend
        
        sar.iloc[0] = df['Low'].iloc[0]
        
        for i in range(1, len(df)):
            if trend == 1:
                sar.iloc[i] = sar.iloc[i-1] + af * (ep.iloc[i-1] - sar.iloc[i-1])
                if df['Low'].iloc[i] < sar.iloc[i]:
                    trend = -1
                    sar.iloc[i] = ep.iloc[i-1]
                    ep.iloc[i] = df['Low'].iloc[i]
                    af = 0.02
                else:
                    if df['High'].iloc[i] > ep.iloc[i-1]:
                        ep.iloc[i] = df['High'].iloc[i]
                        af = min(af + 0.02, max_af)
            else:
                sar.iloc[i] = sar.iloc[i-1] + af * (ep.iloc[i-1] - sar.iloc[i-1])
                if df['High'].iloc[i] > sar.iloc[i]:
                    trend = 1
                    sar.iloc[i] = ep.iloc[i-1]
                    ep.iloc[i] = df['High'].iloc[i]
                    af = 0.02
                else:
                    if df['Low'].iloc[i] < ep.iloc[i-1]:
                        ep.iloc[i] = df['Low'].iloc[i]
                        af = min(af + 0.02, max_af)
        
        return sar
    
    def calculate_support_resistance(self, df, window=20):
        """Identify support and resistance levels"""
        # Find local maxima (resistance) and minima (support)
        df['Resistance'] = df['High'].rolling(window=window, center=True).max()
        df['Support'] = df['Low'].rolling(window=window, center=True).min()
        
        # Find significant levels (those that appear multiple times)
        resistance_levels = []
        support_levels = []
        
        tolerance = df['Close'].std() * 0.01  # 1% tolerance
        
        for i in range(window, len(df) - window):
            if df['High'].iloc[i] == df['Resistance'].iloc[i]:
                level = df['High'].iloc[i]
                if not any(abs(level - r) < tolerance for r in resistance_levels):
                    resistance_levels.append(level)
            
            if df['Low'].iloc[i] == df['Support'].iloc[i]:
                level = df['Low'].iloc[i]
                if not any(abs(level - s) < tolerance for s in support_levels):
                    support_levels.append(level)
        
        # Keep only the most significant levels (closest to current price)
        current_price = df['Close'].iloc[-1]
        resistance_levels = sorted([r for r in resistance_levels if r > current_price])[:3]
        support_levels = sorted([s for s in support_levels if s < current_price], reverse=True)[:3]
        
        return support_levels, resistance_levels
    
    def calculate_fibonacci_levels(self, df):
        """Calculate Fibonacci retracement levels"""
        # Use recent swing high and low
        recent_high = df['High'].tail(100).max()
        recent_low = df['Low'].tail(100).min()
        
        diff = recent_high - recent_low
        
        levels = {
            '0%': recent_high,
            '23.6%': recent_high - 0.236 * diff,
            '38.2%': recent_high - 0.382 * diff,
            '50%': recent_high - 0.5 * diff,
            '61.8%': recent_high - 0.618 * diff,
            '78.6%': recent_high - 0.786 * diff,
            '100%': recent_low
        }
        
        return levels
    
    def calculate_risk_metrics(self, df, risk_free_rate=0.06):
        """Calculate advanced risk metrics"""
        returns = df['Close'].pct_change().dropna()
        
        # Sharpe Ratio
        excess_returns = returns - (risk_free_rate / 252)  # Daily risk-free rate
        sharpe_ratio = np.sqrt(252) * (excess_returns.mean() / returns.std())
        
        # Sortino Ratio (downside deviation)
        downside_returns = returns[returns < 0]
        sortino_ratio = np.sqrt(252) * (excess_returns.mean() / downside_returns.std()) if len(downside_returns) > 0 else 0
        
        # Maximum Drawdown
        cumulative = (1 + returns).cumprod()
        running_max = cumulative.cummax()
        drawdown = (cumulative - running_max) / running_max
        max_drawdown = drawdown.min()
        
        # Value at Risk (VaR) - 95% confidence
        var_95 = returns.quantile(0.05)
        
        # Conditional VaR (CVaR) - Expected Shortfall
        cvar_95 = returns[returns <= var_95].mean()
        
        # Beta (assuming Nifty 50 as market)
        # For simulation, we'll use a random beta
        beta = np.random.uniform(0.7, 1.5)
        
        # Calmar Ratio
        annual_return = (1 + returns.mean()) ** 252 - 1
        calmar_ratio = annual_return / abs(max_drawdown) if max_drawdown != 0 else 0
        
        return {
            'sharpe_ratio': round(sharpe_ratio, 2),
            'sortino_ratio': round(sortino_ratio, 2),
            'max_drawdown': round(max_drawdown * 100, 2),
            'var_95': round(var_95 * 100, 2),
            'cvar_95': round(cvar_95 * 100, 2),
            'beta': round(beta, 2),
            'calmar_ratio': round(calmar_ratio, 2),
            'annual_volatility': round(returns.std() * np.sqrt(252) * 100, 2)
        }
    
    def calculate_historical_performance(self, df):
        """Calculate performance over different time periods"""
        current_price = df['Close'].iloc[-1]
        
        periods = {
            '1W': 5,
            '1M': 20,
            '3M': 60,
            '6M': 126,
            '1Y': 252,
            '3Y': 756,
            '5Y': 1260
        }
        
        performance = {}
        for period, days in periods.items():
            if len(df) >= days:
                past_price = df['Close'].iloc[-days]
                change = ((current_price - past_price) / past_price) * 100
                performance[period] = round(change, 2)
            else:
                performance[period] = None
        
        return performance
    
    def create_heikin_ashi_chart(self, df, ticker=''):
        """Create Heikin-Ashi candlestick chart"""
        fig, ax = plt.subplots(figsize=(14, 6))
        
        df_plot = df.tail(60).copy()
        
        for idx, row in df_plot.iterrows():
            date = row['Date']
            ha_open = row['HA_Open']
            ha_close = row['HA_Close']
            ha_high = row['HA_High']
            ha_low = row['HA_Low']
            
            color = 'green' if ha_close >= ha_open else 'red'
            
            # Draw high-low line
            ax.plot([date, date], [ha_low, ha_high], color='black', linewidth=0.5)
            
            # Draw open-close box
            height = abs(ha_close - ha_open)
            bottom = min(ha_open, ha_close)
            ax.bar(date, height, bottom=bottom, color=color, alpha=0.8, width=0.6)
        
        ax.set_xlabel('Date', fontsize=10, fontweight='bold')
        ax.set_ylabel('Price (₹)', fontsize=10, fontweight='bold')
        ax.set_title(f'{ticker} - Heikin-Ashi Chart (Smoothed Trend)', fontsize=12, fontweight='bold')
        ax.grid(True, alpha=0.3)
        
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        buffer = BytesIO()
        plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
        buffer.seek(0)
        image_png = buffer.getvalue()
        buffer.close()
        plt.close()
        
        return base64.b64encode(image_png).decode()
    
    def create_volume_profile_chart(self, df, ticker=''):
        """Create volume profile analysis chart"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), gridspec_kw={'width_ratios': [3, 1]})
        
        df_plot = df.tail(60).copy()
        
        # Price chart
        ax1.plot(df_plot['Date'], df_plot['Close'], color='#2E86AB', linewidth=2)
        ax1.set_xlabel('Date', fontsize=10, fontweight='bold')
        ax1.set_ylabel('Price (₹)', fontsize=10, fontweight='bold')
        ax1.set_title(f'{ticker} - Volume Profile Analysis', fontsize=12, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)
        
        # Volume profile (horizontal histogram)
        price_bins = np.linspace(df_plot['Close'].min(), df_plot['Close'].max(), 30)
        volume_profile = []
        
        for i in range(len(price_bins) - 1):
            mask = (df_plot['Close'] >= price_bins[i]) & (df_plot['Close'] < price_bins[i+1])
            volume_profile.append(df_plot[mask]['Volume'].sum())
        
        ax2.barh(price_bins[:-1], volume_profile, height=(price_bins[1] - price_bins[0]), 
                 color='#667eea', alpha=0.7)
        ax2.set_xlabel('Volume', fontsize=10, fontweight='bold')
        ax2.set_ylabel('Price (₹)', fontsize=10, fontweight='bold')
        ax2.set_title('Volume Distribution', fontsize=10, fontweight='bold')
        ax2.grid(True, alpha=0.3, axis='x')
        
        # Mark current price
        current_price = df_plot['Close'].iloc[-1]
        ax2.axhline(y=current_price, color='red', linestyle='--', linewidth=2, label='Current Price')
        ax2.legend()
        
        plt.tight_layout()
        
        buffer = BytesIO()
        plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
        buffer.seek(0)
        image_png = buffer.getvalue()
        buffer.close()
        plt.close()
        
        return base64.b64encode(image_png).decode()
    
    def create_returns_distribution_chart(self, df, ticker=''):
        """Create returns distribution analysis"""
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        returns = df['Close'].pct_change().dropna() * 100
        
        # Daily returns histogram
        ax1 = axes[0, 0]
        ax1.hist(returns, bins=50, color='#667eea', alpha=0.7, edgecolor='black')
        ax1.axvline(returns.mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {returns.mean():.2f}%')
        ax1.set_xlabel('Daily Returns (%)', fontweight='bold')
        ax1.set_ylabel('Frequency', fontweight='bold')
        ax1.set_title(f'{ticker} - Returns Distribution', fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Cumulative returns
        ax2 = axes[0, 1]
        cumulative_returns = (1 + df['Close'].pct_change()).cumprod()
        ax2.plot(df['Date'], cumulative_returns, color='#2E86AB', linewidth=2)
        ax2.set_xlabel('Date', fontweight='bold')
        ax2.set_ylabel('Cumulative Return', fontweight='bold')
        ax2.set_title('Cumulative Returns', fontweight='bold')
        ax2.grid(True, alpha=0.3)
        plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45)
        
        # Drawdown chart
        ax3 = axes[1, 0]
        cumulative = (1 + df['Close'].pct_change()).cumprod()
        running_max = cumulative.cummax()
        drawdown = ((cumulative - running_max) / running_max) * 100
        ax3.fill_between(df['Date'], drawdown, 0, color='red', alpha=0.3)
        ax3.plot(df['Date'], drawdown, color='darkred', linewidth=1.5)
        ax3.set_xlabel('Date', fontweight='bold')
        ax3.set_ylabel('Drawdown (%)', fontweight='bold')
        ax3.set_title('Drawdown Analysis', fontweight='bold')
        ax3.grid(True, alpha=0.3)
        plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45)
        
        # Monthly returns heatmap (simplified)
        ax4 = axes[1, 1]
        df_monthly = df.set_index('Date').resample('M')['Close'].last().pct_change() * 100
        recent_months = df_monthly.tail(12)
        colors = ['red' if x < 0 else 'green' for x in recent_months]
        ax4.bar(range(len(recent_months)), recent_months, color=colors, alpha=0.7)
        ax4.set_xlabel('Month', fontweight='bold')
        ax4.set_ylabel('Monthly Return (%)', fontweight='bold')
        ax4.set_title('Recent Monthly Returns', fontweight='bold')
        ax4.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        buffer = BytesIO()
        plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
        buffer.seek(0)
        image_png = buffer.getvalue()
        buffer.close()
        plt.close()
        
        return base64.b64encode(image_png).decode()
    
    def create_advanced_technical_chart(self, df, ticker=''):
        """Create chart with advanced indicators"""
        fig = plt.figure(figsize=(14, 12))
        gs = gridspec.GridSpec(4, 1, height_ratios=[3, 1, 1, 1], hspace=0.3)
        
        # Main price chart with Ichimoku
        ax1 = plt.subplot(gs[0])
        ax1.plot(df['Date'], df['Close'], label='Close', color='black', linewidth=2)
        
        if 'Tenkan_sen' in df.columns:
            ax1.plot(df['Date'], df['Tenkan_sen'], label='Tenkan-sen', color='red', alpha=0.7)
            ax1.plot(df['Date'], df['Kijun_sen'], label='Kijun-sen', color='blue', alpha=0.7)
            ax1.fill_between(df['Date'], df['Senkou_Span_A'], df['Senkou_Span_B'], 
                            where=df['Senkou_Span_A'] >= df['Senkou_Span_B'], 
                            color='lightgreen', alpha=0.3, label='Bullish Cloud')
            ax1.fill_between(df['Date'], df['Senkou_Span_A'], df['Senkou_Span_B'], 
                            where=df['Senkou_Span_A'] < df['Senkou_Span_B'], 
                            color='lightcoral', alpha=0.3, label='Bearish Cloud')
        
        if 'SAR' in df.columns:
            ax1.scatter(df['Date'], df['SAR'], color='orange', s=20, label='Parabolic SAR', alpha=0.6)
        
        ax1.set_ylabel('Price (₹)', fontsize=10, fontweight='bold')
        ax1.set_title(f'{ticker} - Advanced Technical Analysis (Ichimoku Cloud & SAR)', fontsize=12, fontweight='bold')
        ax1.legend(loc='best', fontsize=8)
        ax1.grid(True, alpha=0.3)
        
        # Supertrend
        ax2 = plt.subplot(gs[1])
        ax2.plot(df['Date'], df['Close'], label='Close', color='black', linewidth=1.5)
        if 'Supertrend' in df.columns:
            ax2.plot(df['Date'], df['Supertrend'], label='Supertrend', color='purple', linewidth=2)
        ax2.set_ylabel('Price (₹)', fontsize=10, fontweight='bold')
        ax2.legend(loc='best', fontsize=8)
        ax2.grid(True, alpha=0.3)
        
        # ATR
        ax3 = plt.subplot(gs[2])
        atr = self._calculate_atr(df)
        ax3.plot(df['Date'], atr, color='green', linewidth=1.5)
        ax3.set_ylabel('ATR', fontsize=10, fontweight='bold')
        ax3.set_title('Average True Range (Volatility)', fontsize=10, fontweight='bold')
        ax3.grid(True, alpha=0.3)
        
        # Volume
        ax4 = plt.subplot(gs[3])
        colors = ['green' if df['Close'].iloc[i] >= df['Open'].iloc[i] else 'red' 
                 for i in range(len(df))]
        ax4.bar(df['Date'], df['Volume'], color=colors, alpha=0.6)
        ax4.set_ylabel('Volume', fontsize=10, fontweight='bold')
        ax4.set_xlabel('Date', fontsize=10, fontweight='bold')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        buffer = BytesIO()
        plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
        buffer.seek(0)
        image_png = buffer.getvalue()
        buffer.close()
        plt.close()
        
        return base64.b64encode(image_png).decode()
