import pandas as pd
import numpy as np
from pathlib import Path

# 加载数据
all_data = [pd.read_csv(file) for file in Path("C:/Users/17258/Desktop/au").rglob('*.csv')]
df = pd.concat(all_data)

# 确保关键列存在
if 'Date' not in df.columns and 'Timestamp' in df.columns:
    df['Date'] = pd.to_datetime(df['Timestamp']).dt.date

# 处理InstrumentID
instrument_col = next((col for col in ['InstrumentID', 'Instrument', 'Symbol', 'Contract'] 
                      if col in df.columns), 'AU')
if instrument_col != 'AU':
    df.rename(columns={instrument_col: 'InstrumentID'}, inplace=True)
else:
    df['InstrumentID'] = 'AU'

# 定义聚合规则
agg_rules = {
    'Turnover': 'sum', 'Volume': 'sum', 'AccTurnover': 'last', 'AccVolume': 'last',
    'LastPrice': 'last', 'OpenPrice': 'first', 'ClosePrice': 'last', 
    'HighPrice': 'max', 'LowPrice': 'min', 'AvgPrice': 'mean',
    'PreLastPrice': 'first', 'PreClosePrice': 'first',
    'UpperLimitPrice': 'first', 'LowerLimitPrice': 'first',
    'AskPrice1': 'mean', 'AskPrice2': 'mean', 'AskPrice3': 'mean', 
    'AskPrice4': 'mean', 'AskPrice5': 'mean',
    'BidPrice1': 'mean', 'BidPrice2': 'mean', 'BidPrice3': 'mean', 
    'BidPrice4': 'mean', 'BidPrice5': 'mean',
    'AskVolume1': 'mean', 'AskVolume2': 'mean', 'AskVolume3': 'mean', 
    'AskVolume4': 'mean', 'AskVolume5': 'mean',
    'BidVolume1': 'mean', 'BidVolume2': 'mean', 'BidVolume3': 'mean', 
    'BidVolume4': 'mean', 'BidVolume5': 'mean',
    'BuyPrice': 'mean', 'SellPrice': 'mean',
    'AvgAskPrice1': 'mean', 'AvgBidPrice1': 'mean',
    'AvgAskVolume1': 'mean', 'AvgBidVolume1': 'mean'
}

# 聚合数据
daily_df = (
    df.groupby(['Date', 'InstrumentID'])
    .agg({k: v for k, v in agg_rules.items() if k in df.columns})
    .reset_index()
)

# 添加VWAP
if 'Turnover' in daily_df and 'Volume' in daily_df:
    daily_df['AvgLastPrice'] = daily_df['Turnover'] / daily_df['Volume'].replace(0, np.nan)
    daily_df['AvgLastPrice'].fillna(0, inplace=True)

daily_df.to_csv('C:/Users/17258/Desktop/au_daily_data.csv',index = False)