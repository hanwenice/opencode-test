import click
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import os

# 模擬 NautilusTrader 執行腳本
# 注意：在真實 NautilusTrader 項目中，通常會使用 CLI 來啟動 backtest engine
# 這裡建立一個參數化的入口腳本，並示範資料準備

@click.command()
@click.option('--symbol', default='SPY', help='交易標的 (e.g., SPY)')
@click.option('--window', default=20, help='布林通道窗口期')
@click.option('--std-dev', default=2.0, help='標準差倍數')
@click.option('--start-date', default=(datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d'), help='開始日期 (YYYY-MM-DD)')
def run_backtest(symbol, window, std_dev, start_date):
    """執行布林通道回測"""
    click.echo(f"準備執行 {symbol} 的回測...")
    click.echo(f"參數: 窗口期={window}, 標準差={std_dev}, 開始日期={start_date}")
    
    # 資料準備 (透過 yfinance)
    click.echo("從 yfinance 下載資料...")
    data = yf.download(symbol, start=start_date)
    
    if data.empty:
        click.echo("資料下載失敗或為空！")
        return

    # 保存為 CSV 以供 NautilusTrader 讀取
    output_file = f"{symbol.lower()}_data.csv"
    data.to_csv(output_file)
    click.echo(f"資料已保存至: {os.path.abspath(output_file)}")
    
    # 這裡會是啟動 NautilusTrader 引擎的指令
    # 由於完整 NautilusTrader 項目結構複雜，這裡模擬啟動過程
    click.echo("正在啟動 NautilusTrader 回測引擎 (模擬)...")
    
    # 策略載入與邏輯執行會在此處
    click.echo("策略執行完成。")

if __name__ == '__main__':
    run_backtest()
