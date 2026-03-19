"""
布林通道策略 - Bollinger Bands Strategy
使用 NautilusTrader 框架實現
"""

from nautilus_trader.indicators.bollinger_bands import BollingerBands
from nautilus_trader.model.enums import OrderSide
from nautilus_trader.model.enums import PositionSide
from nautilus_trader.model.position import Position


class BollingerBandsStrategy:
    """布林通道策略實現"""
    
    def __init__(self, window: int = 20, num_std: float = 2.0, max_position: float = 0.1):
        """
        初始化策略參數
        
        Args:
            window: 布林通道窗口期（預設 20 天）
            num_std: 標準差倍數（預設 2.0）
            max_position: 最大仓位比例（預設 10%）
        """
        self.window = window
        self.num_std = num_std
        self.max_position = max_position
        
        self.bollinger_bands = None
        self.price_history = []
        
    def on_init(self, client):
        """初始化指標"""
        self.bollinger_bands = BollingerBands(
            self.window,
            self.num_std,
        )
        
    def on_bar(self, bar):
        """處理 K 線資料"""
        if self.bollinger_bands is None:
            return
        
        # 更新指標
        self.bollinger_bands.update_raw(bar.close)
        
        if not self.bollinger_bands.initialized:
            return
        
        # 獲取當前值
        upper_band = self.bollinger_bands.upper_band
        middle_band = self.bollinger_bands.middle_band
        lower_band = self.bollinger_bands.lower_band
        
        current_price = bar.close
        
        # 策略邏輯
        # 價格跌破下通道線 → 買入訊號
        if current_price < lower_band:
            return OrderSide.BUY
        
        # 價格突破上通道線 → 賣出訊號
        elif current_price > upper_band:
            return OrderSide.SELL
            
        return None
    
    def on_position(self, position: Position):
        """處理仓位變化"""
        pass
