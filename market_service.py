# -*- coding: utf-8 -*-
"""
خدمة السوق - جلب البيانات الحية من yfinance
"""

import yfinance as yf
from datetime import datetime, timedelta
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def calculate_rsi(prices, period=14):
    """حساب مؤشر القوة النسبية RSI"""
    if len(prices) < period + 1:
        return 50  # قيمة افتراضية
    
    deltas = [prices[i] - prices[i-1] for i in range(1, len(prices))]
    gains = [d if d > 0 else 0 for d in deltas]
    losses = [-d if d < 0 else 0 for d in deltas]
    
    avg_gain = sum(gains[-period:]) / period
    avg_loss = sum(losses[-period:]) / period
    
    if avg_loss == 0:
        return 100
    
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return round(rsi, 2)


def calculate_macd(prices):
    """حساب MACD"""
    if len(prices) < 26:
        return 0, 0
    
    def ema(data, period):
        multiplier = 2 / (period + 1)
        ema_val = sum(data[:period]) / period
        for price in data[period:]:
            ema_val = (price - ema_val) * multiplier + ema_val
        return ema_val
    
    ema_12 = ema(prices, 12)
    ema_26 = ema(prices, 26)
    macd_line = ema_12 - ema_26
    signal_line = macd_line * 0.9  # تبسيط
    
    return round(macd_line, 4), round(signal_line, 4)


def calculate_bollinger(prices, period=20):
    """حساب نطاقات بولنجر"""
    if len(prices) < period:
        avg = prices[-1] if prices else 100
        return avg * 1.02, avg * 0.98, avg
    
    sma = sum(prices[-period:]) / period
    variance = sum((p - sma) ** 2 for p in prices[-period:]) / period
    std = variance ** 0.5
    
    upper = sma + (2 * std)
    lower = sma - (2 * std)
    
    return round(upper, 2), round(lower, 2), round(sma, 2)


def fetch_stock_data(symbol: str) -> dict:
    """جلب بيانات سهم واحد"""
    try:
        ticker = yf.Ticker(symbol)
        
        # جلب البيانات التاريخية
        hist = ticker.history(period="1mo")
        
        if hist.empty:
            logger.warning(f"لا توجد بيانات لـ {symbol}")
            return None
        
        # السعر الحالي والتغير
        current_price = float(hist['Close'].iloc[-1])
        prev_price = float(hist['Close'].iloc[-2]) if len(hist) > 1 else current_price
        change = ((current_price - prev_price) / prev_price) * 100
        volume = int(hist['Volume'].iloc[-1])
        
        # الأسعار للمؤشرات
        prices = hist['Close'].tolist()
        
        # حساب المؤشرات
        rsi = calculate_rsi(prices)
        macd, macd_signal = calculate_macd(prices)
        bb_upper, bb_lower, sma_20 = calculate_bollinger(prices)
        sma_50 = sum(prices[-50:]) / min(len(prices), 50)
        
        return {
            "symbol": symbol,
            "price": round(current_price, 2),
            "change": round(change, 2),
            "volume": volume,
            "rsi": rsi,
            "macd": macd,
            "macd_signal": macd_signal,
            "bb_upper": bb_upper,
            "bb_lower": bb_lower,
            "sma_20": round(sma_20, 2),
            "sma_50": round(sma_50, 2),
            "high": round(float(hist['High'].iloc[-1]), 2),
            "low": round(float(hist['Low'].iloc[-1]), 2),
            "open": round(float(hist['Open'].iloc[-1]), 2),
        }
        
    except Exception as e:
        logger.error(f"خطأ في جلب بيانات {symbol}: {e}")
        return None


def fetch_all_stocks(symbols: list) -> dict:
    """جلب بيانات جميع الأسهم"""
    results = {}
    for symbol in symbols:
        data = fetch_stock_data(symbol)
        if data:
            results[symbol] = data
    return results
