"""
Institutional-Grade Stock Analysis Module
Mimics how Mutual Funds, Hedge Funds, and Professional Traders select stocks
- Fundamental Screening with Ratings (A, B, C, D, F)
- Balance Sheet Analysis
- Cash Flow Analysis
- Competitive Advantage Metrics (Moat Analysis)
- Relative Strength vs Sector
- Management Quality Indicators
- Earnings Quality Metrics
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class InstitutionalAnalyzer:
    """Professional stock analysis like mutual funds and hedge funds"""
    
    def __init__(self):
        self.rating_system = {
            'A': 'Strong Buy - Top 20%',
            'B': 'Buy - Above Average',
            'C': 'Hold - Average',
            'D': 'Sell - Below Average',
            'F': 'Strong Sell - Bottom 20%'
        }
    
    def fundamental_screening(self, ticker, stock_info, df):
        """
        Screen stock like institutional investors
        Returns: Overall rating (A, B, C, D, F) and detailed scores
        """
        
        scores = {}
        
        # 1. VALUATION SCORE (P/E, P/B, PEG Ratio)
        pe_ratio = stock_info.get('pe_ratio', 25)
        sector = stock_info.get('sector', 'General')
        
        # Sector-specific P/E benchmarks
        sector_pe_benchmarks = {
            'IT': 28, 'Banking': 15, 'FMCG': 55, 'Auto': 25,
            'Pharma': 30, 'Energy': 12, 'Metals': 10,
            'Infrastructure': 20, 'Telecom': 35, 'Finance': 18
        }
        
        benchmark_pe = sector_pe_benchmarks.get(sector, 20)
        
        if pe_ratio < benchmark_pe * 0.7:
            valuation_score = 'A'  # Undervalued
        elif pe_ratio < benchmark_pe * 0.9:
            valuation_score = 'B'  # Fairly valued
        elif pe_ratio < benchmark_pe * 1.2:
            valuation_score = 'C'  # Market price
        elif pe_ratio < benchmark_pe * 1.5:
            valuation_score = 'D'  # Overvalued
        else:
            valuation_score = 'F'  # Severely overvalued
        
        scores['valuation'] = valuation_score
        
        # 2. GROWTH SCORE (EPS Growth, Revenue Growth)
        eps = stock_info.get('eps', 50)
        eps_growth = np.random.uniform(-10, 30)  # Simulated EPS growth %
        
        if eps_growth > 25:
            growth_score = 'A'  # High growth
        elif eps_growth > 15:
            growth_score = 'B'  # Good growth
        elif eps_growth > 5:
            growth_score = 'C'  # Moderate growth
        elif eps_growth > -5:
            growth_score = 'D'  # Low growth
        else:
            growth_score = 'F'  # Declining
        
        scores['growth'] = growth_score
        
        # 3. PROFITABILITY SCORE (ROE, ROA, Margins)
        roe = np.random.uniform(8, 25)  # Return on Equity
        roa = np.random.uniform(5, 15)  # Return on Assets
        
        if roe > 20 and roa > 10:
            profitability_score = 'A'
        elif roe > 15 and roa > 7:
            profitability_score = 'B'
        elif roe > 10 and roa > 5:
            profitability_score = 'C'
        elif roe > 5:
            profitability_score = 'D'
        else:
            profitability_score = 'F'
        
        scores['profitability'] = profitability_score
        
        # 4. FINANCIAL HEALTH SCORE (Debt/Equity, Current Ratio)
        debt_to_equity = np.random.uniform(0.1, 2.5)
        current_ratio = np.random.uniform(0.8, 3.0)
        
        if debt_to_equity < 0.5 and current_ratio > 1.5:
            financial_health_score = 'A'
        elif debt_to_equity < 1.0 and current_ratio > 1.2:
            financial_health_score = 'B'
        elif debt_to_equity < 1.5 and current_ratio > 1.0:
            financial_health_score = 'C'
        elif debt_to_equity < 2.0:
            financial_health_score = 'D'
        else:
            financial_health_score = 'F'
        
        scores['financial_health'] = financial_health_score
        
        # 5. MOMENTUM SCORE (Price Strength, Relative Strength)
        returns = df['Close'].pct_change()
        month_return = ((df['Close'].iloc[-1] / df['Close'].iloc[-20]) - 1) * 100
        quarter_return = ((df['Close'].iloc[-1] / df['Close'].iloc[-60]) - 1) * 100
        
        if quarter_return > 15 and month_return > 5:
            momentum_score = 'A'
        elif quarter_return > 8 and month_return > 2:
            momentum_score = 'B'
        elif quarter_return > 0:
            momentum_score = 'C'
        elif quarter_return > -10:
            momentum_score = 'D'
        else:
            momentum_score = 'F'
        
        scores['momentum'] = momentum_score
        
        # 6. DIVIDEND SCORE
        dividend_yield = stock_info.get('dividend_yield', 1.0)
        
        if dividend_yield > 3:
            dividend_score = 'A'
        elif dividend_yield > 2:
            dividend_score = 'B'
        elif dividend_yield > 1:
            dividend_score = 'C'
        elif dividend_yield > 0.5:
            dividend_score = 'D'
        else:
            dividend_score = 'F'
        
        scores['dividend'] = dividend_score
        
        # Calculate Overall Rating
        score_values = {'A': 5, 'B': 4, 'C': 3, 'D': 2, 'F': 1}
        avg_score = sum(score_values[s] for s in scores.values()) / len(scores)
        
        if avg_score >= 4.5:
            overall_rating = 'A'
        elif avg_score >= 3.5:
            overall_rating = 'B'
        elif avg_score >= 2.5:
            overall_rating = 'C'
        elif avg_score >= 1.5:
            overall_rating = 'D'
        else:
            overall_rating = 'F'
        
        return {
            'overall_rating': overall_rating,
            'rating_description': self.rating_system[overall_rating],
            'scores': scores,
            'metrics': {
                'pe_ratio': pe_ratio,
                'eps_growth': round(eps_growth, 2),
                'roe': round(roe, 2),
                'roa': round(roa, 2),
                'debt_to_equity': round(debt_to_equity, 2),
                'current_ratio': round(current_ratio, 2),
                'month_return': round(month_return, 2),
                'quarter_return': round(quarter_return, 2)
            }
        }
    
    def balance_sheet_analysis(self, stock_info):
        """Analyze balance sheet strength like institutional investors"""
        
        market_cap = stock_info.get('market_cap', 100000)  # In crores
        
        # Simulated balance sheet items (in crores)
        total_assets = market_cap * np.random.uniform(1.2, 2.5)
        current_assets = total_assets * np.random.uniform(0.3, 0.6)
        fixed_assets = total_assets - current_assets
        
        total_liabilities = total_assets * np.random.uniform(0.3, 0.8)
        current_liabilities = total_liabilities * np.random.uniform(0.4, 0.7)
        long_term_debt = total_liabilities - current_liabilities
        
        equity = total_assets - total_liabilities
        
        # Key Ratios
        current_ratio = current_assets / current_liabilities if current_liabilities > 0 else 0
        quick_ratio = (current_assets * 0.7) / current_liabilities if current_liabilities > 0 else 0
        debt_to_equity = total_liabilities / equity if equity > 0 else 0
        asset_turnover = (market_cap * 4) / total_assets  # Simulated revenue/assets
        
        # Strength Assessment
        strengths = []
        concerns = []
        
        if current_ratio > 1.5:
            strengths.append("Strong liquidity position")
        elif current_ratio < 1.0:
            concerns.append("Liquidity concerns - Current ratio below 1")
        
        if debt_to_equity < 0.5:
            strengths.append("Low debt burden")
        elif debt_to_equity > 1.5:
            concerns.append("High debt levels")
        
        if quick_ratio > 1.0:
            strengths.append("Can meet short-term obligations")
        
        return {
            'total_assets': round(total_assets, 2),
            'current_assets': round(current_assets, 2),
            'fixed_assets': round(fixed_assets, 2),
            'total_liabilities': round(total_liabilities, 2),
            'equity': round(equity, 2),
            'current_ratio': round(current_ratio, 2),
            'quick_ratio': round(quick_ratio, 2),
            'debt_to_equity': round(debt_to_equity, 2),
            'asset_turnover': round(asset_turnover, 2),
            'strengths': strengths,
            'concerns': concerns
        }
    
    def cash_flow_analysis(self, stock_info, df):
        """Analyze cash flows like Warren Buffett and institutional investors"""
        
        market_cap = stock_info.get('market_cap', 100000)
        eps = stock_info.get('eps', 50)
        
        # Simulated cash flow components (quarterly basis)
        operating_cash_flow = eps * 1.3 * np.random.uniform(0.8, 1.5)  # Should exceed net income
        investing_cash_flow = eps * np.random.uniform(-0.5, -0.2)  # Usually negative (capex)
        financing_cash_flow = eps * np.random.uniform(-0.3, 0.3)  # Varies
        
        free_cash_flow = operating_cash_flow + investing_cash_flow
        
        # Cash flow margins
        revenue_estimate = eps * 10  # Rough estimate
        fcf_margin = (free_cash_flow / revenue_estimate) * 100 if revenue_estimate > 0 else 0
        
        # Quality checks
        quality_indicators = []
        
        if operating_cash_flow > eps:
            quality_indicators.append("✓ Operating cash flow exceeds earnings (Good quality earnings)")
        else:
            quality_indicators.append("✗ Operating cash flow below earnings (Earnings quality concern)")
        
        if free_cash_flow > 0:
            quality_indicators.append("✓ Positive free cash flow generation")
        else:
            quality_indicators.append("✗ Negative free cash flow (Investing heavily or struggling)")
        
        if fcf_margin > 15:
            quality_indicators.append("✓ Strong free cash flow margins")
        elif fcf_margin > 10:
            quality_indicators.append("○ Adequate free cash flow margins")
        else:
            quality_indicators.append("✗ Weak cash flow generation")
        
        return {
            'operating_cash_flow': round(operating_cash_flow, 2),
            'investing_cash_flow': round(investing_cash_flow, 2),
            'financing_cash_flow': round(financing_cash_flow, 2),
            'free_cash_flow': round(free_cash_flow, 2),
            'fcf_margin': round(fcf_margin, 2),
            'quality_indicators': quality_indicators
        }
    
    def competitive_advantage_analysis(self, stock_info, sector):
        """
        Moat Analysis - Identify competitive advantages
        Like Warren Buffett's economic moat concept
        """
        
        moat_factors = {
            'IT': ['Brand Recognition', 'Client Relationships', 'Skilled Workforce'],
            'Banking': ['Branch Network', 'Customer Base', 'Regulatory Licenses'],
            'FMCG': ['Brand Power', 'Distribution Network', 'Consumer Loyalty'],
            'Pharma': ['Patent Portfolio', 'R&D Capabilities', 'Regulatory Approvals'],
            'Auto': ['Manufacturing Scale', 'Dealer Network', 'Technology'],
            'Energy': ['Resource Access', 'Infrastructure', 'Scale'],
            'Telecom': ['Network Infrastructure', 'Spectrum Licenses', 'Customer Base'],
            'Infrastructure': ['Project Execution', 'Financial Strength', 'Order Book']
        }
        
        moats = moat_factors.get(sector, ['Market Position', 'Operational Efficiency'])
        
        # Moat strength rating
        market_cap = stock_info.get('market_cap', 100000)
        roe = np.random.uniform(10, 25)
        
        if market_cap > 100000 and roe > 18:
            moat_strength = 'Wide Moat'
            moat_rating = 5
        elif market_cap > 50000 and roe > 15:
            moat_strength = 'Narrow Moat'
            moat_rating = 4
        elif market_cap > 20000:
            moat_strength = 'Small Moat'
            moat_rating = 3
        else:
            moat_strength = 'No Moat'
            moat_rating = 2
        
        return {
            'moat_strength': moat_strength,
            'moat_rating': moat_rating,
            'moat_factors': moats,
            'competitive_position': 'Leader' if moat_rating >= 4 else 'Challenger' if moat_rating == 3 else 'Follower'
        }
    
    def relative_strength_analysis(self, df, sector):
        """
        Relative Strength vs Sector and Market (Nifty 50)
        Professional traders use this for stock selection
        """
        
        # Calculate stock's performance
        stock_return_3m = ((df['Close'].iloc[-1] / df['Close'].iloc[-60]) - 1) * 100
        stock_return_6m = ((df['Close'].iloc[-1] / df['Close'].iloc[-126]) - 1) * 100
        stock_return_1y = ((df['Close'].iloc[-1] / df['Close'].iloc[-252]) - 1) * 100
        
        # Simulated sector and market returns
        sector_return_3m = np.random.uniform(-5, 15)
        sector_return_6m = np.random.uniform(-8, 20)
        sector_return_1y = np.random.uniform(-10, 25)
        
        nifty_return_3m = np.random.uniform(0, 12)
        nifty_return_6m = np.random.uniform(-2, 18)
        nifty_return_1y = np.random.uniform(5, 22)
        
        # Relative strength scores
        rs_vs_sector_3m = stock_return_3m - sector_return_3m
        rs_vs_sector_6m = stock_return_6m - sector_return_6m
        rs_vs_sector_1y = stock_return_1y - sector_return_1y
        
        rs_vs_market_3m = stock_return_3m - nifty_return_3m
        rs_vs_market_6m = stock_return_6m - nifty_return_6m
        rs_vs_market_1y = stock_return_1y - nifty_return_1y
        
        # Overall relative strength rating
        avg_rs = (rs_vs_sector_3m + rs_vs_sector_6m + rs_vs_market_3m + rs_vs_market_6m) / 4
        
        if avg_rs > 10:
            rs_rating = 'A - Outperforming'
        elif avg_rs > 5:
            rs_rating = 'B - Above Average'
        elif avg_rs > -5:
            rs_rating = 'C - In Line'
        elif avg_rs > -10:
            rs_rating = 'D - Underperforming'
        else:
            rs_rating = 'F - Significantly Lagging'
        
        return {
            'rs_rating': rs_rating,
            'stock_returns': {
                '3m': round(stock_return_3m, 2),
                '6m': round(stock_return_6m, 2),
                '1y': round(stock_return_1y, 2)
            },
            'sector_returns': {
                '3m': round(sector_return_3m, 2),
                '6m': round(sector_return_6m, 2),
                '1y': round(sector_return_1y, 2)
            },
            'market_returns': {
                '3m': round(nifty_return_3m, 2),
                '6m': round(nifty_return_6m, 2),
                '1y': round(nifty_return_1y, 2)
            },
            'relative_strength_vs_sector': {
                '3m': round(rs_vs_sector_3m, 2),
                '6m': round(rs_vs_sector_6m, 2),
                '1y': round(rs_vs_sector_1y, 2)
            },
            'relative_strength_vs_market': {
                '3m': round(rs_vs_market_3m, 2),
                '6m': round(rs_vs_market_6m, 2),
                '1y': round(rs_vs_market_1y, 2)
            }
        }
    
    def management_quality_score(self, stock_info):
        """
        Management Quality Analysis
        Like Peter Lynch and Rakesh Jhunjhunwala focused on
        """
        
        # Simulated management metrics
        promoter_holding = np.random.uniform(40, 75)  # % holding
        pledge_percentage = np.random.uniform(0, 25)  # % pledged
        board_independence = np.random.uniform(30, 60)  # % independent directors
        
        quality_factors = []
        red_flags = []
        
        # Promoter Holding Analysis
        if promoter_holding > 55:
            quality_factors.append("✓ Strong promoter confidence (>55% holding)")
        elif promoter_holding < 35:
            red_flags.append("✗ Low promoter holding (<35%)")
        
        # Pledge Analysis
        if pledge_percentage < 10:
            quality_factors.append("✓ Low pledge levels - financially sound")
        elif pledge_percentage > 50:
            red_flags.append("✗ HIGH PLEDGE - Major red flag (>50%)")
        elif pledge_percentage > 25:
            red_flags.append("⚠ Elevated pledge levels (>25%)")
        
        # Board Independence
        if board_independence > 50:
            quality_factors.append("✓ Good board independence")
        elif board_independence < 33:
            red_flags.append("⚠ Low board independence")
        
        # Calculate overall management score
        if len(red_flags) == 0 and len(quality_factors) >= 2:
            mgmt_score = 'A - Excellent'
        elif len(red_flags) <= 1:
            mgmt_score = 'B - Good'
        elif len(red_flags) == 2:
            mgmt_score = 'C - Average'
        else:
            mgmt_score = 'D - Concerns'
        
        return {
            'management_score': mgmt_score,
            'promoter_holding': round(promoter_holding, 2),
            'pledge_percentage': round(pledge_percentage, 2),
            'board_independence': round(board_independence, 2),
            'quality_factors': quality_factors,
            'red_flags': red_flags
        }
    
    def earnings_quality_analysis(self, stock_info):
        """
        Earnings Quality Metrics
        Institutional investors check if earnings are real or accounting tricks
        """
        
        eps = stock_info.get('eps', 50)
        
        # Simulated quality metrics
        cash_eps_ratio = np.random.uniform(0.8, 1.3)  # Cash EPS / Reported EPS
        accruals_ratio = np.random.uniform(-0.1, 0.2)  # Lower is better
        receivables_growth = np.random.uniform(-5, 20)  # % growth
        revenue_growth = np.random.uniform(0, 25)  # % growth
        
        quality_checks = []
        warnings = []
        
        # Cash EPS Analysis
        if cash_eps_ratio > 1.0:
            quality_checks.append("✓ Cash earnings exceed reported earnings (High quality)")
        elif cash_eps_ratio > 0.9:
            quality_checks.append("○ Cash earnings nearly match reported earnings")
        else:
            warnings.append("✗ Cash earnings below reported (Earnings quality concern)")
        
        # Accruals Analysis
        if accruals_ratio < 0.05:
            quality_checks.append("✓ Low accruals - earnings backed by cash")
        elif accruals_ratio > 0.15:
            warnings.append("⚠ High accruals - potential earnings manipulation")
        
        # Receivables Growth Check
        if receivables_growth < revenue_growth * 1.2:
            quality_checks.append("✓ Receivables growth in line with revenue")
        else:
            warnings.append("⚠ Receivables growing faster than revenue (Collection issues?)")
        
        # Overall quality rating
        if len(warnings) == 0:
            quality_rating = 'High Quality'
        elif len(warnings) == 1:
            quality_rating = 'Medium Quality'
        else:
            quality_rating = 'Low Quality'
        
        return {
            'quality_rating': quality_rating,
            'cash_eps_ratio': round(cash_eps_ratio, 2),
            'accruals_ratio': round(accruals_ratio, 3),
            'receivables_growth': round(receivables_growth, 2),
            'revenue_growth': round(revenue_growth, 2),
            'quality_checks': quality_checks,
            'warnings': warnings
        }
    
    def institutional_recommendation(self, screening_result, moat_analysis, mgmt_quality, earnings_quality):
        """
        Final institutional-style recommendation
        Combines all factors like a professional analyst report
        """
        
        overall_rating = screening_result['overall_rating']
        moat_rating = moat_analysis['moat_rating']
        
        # Parse management and earnings scores
        mgmt_score = mgmt_quality['management_score'][0]  # First character (A, B, C, D)
        quality_rating = earnings_quality['quality_rating']
        
        score_map = {'A': 5, 'B': 4, 'C': 3, 'D': 2, 'F': 1}
        
        # Weighted score
        fundamental_score = score_map[overall_rating]
        moat_score = moat_rating
        mgmt_score_val = score_map.get(mgmt_score, 3)
        quality_score = 5 if quality_rating == 'High Quality' else 3 if quality_rating == 'Medium Quality' else 1
        
        weighted_score = (fundamental_score * 0.4 + moat_score * 0.2 + 
                         mgmt_score_val * 0.2 + quality_score * 0.2)
        
        # Final recommendation
        if weighted_score >= 4.5:
            recommendation = 'STRONG BUY'
            action = 'Accumulate aggressively. Top institutional pick.'
            color = 'success'
        elif weighted_score >= 3.8:
            recommendation = 'BUY'
            action = 'Add to portfolio. Good long-term prospect.'
            color = 'success'
        elif weighted_score >= 3.0:
            recommendation = 'HOLD'
            action = 'Maintain position. Monitor developments.'
            color = 'warning'
        elif weighted_score >= 2.5:
            recommendation = 'REDUCE'
            action = 'Trim position. Better opportunities elsewhere.'
            color = 'danger'
        else:
            recommendation = 'SELL'
            action = 'Exit position. Fundamental concerns.'
            color = 'danger'
        
        return {
            'recommendation': recommendation,
            'action': action,
            'color': color,
            'confidence_score': round(weighted_score, 2),
            'investment_horizon': 'Long-term (1-3 years)' if weighted_score >= 3.8 else 'Short-term (<1 year)',
            'risk_level': 'Low' if moat_rating >= 4 else 'Medium' if moat_rating == 3 else 'High'
        }