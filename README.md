# 指数オプション戦略のバックテスト試作

SPY の日次価格から、ストラドルがボラティリティで儲かる様子を極端に単純化した計算です。インプライドボラティリティ、Greeks、オプション板は計算していません。

## 中身

- `options_data_collector.py` — 価格系列を取るための短いスクリプト
- `options_strategy_backtest.py` — `yfinance` で SPY をダウンロードし、絶対リターンをストラドル損益の代理として累積する

## 動かし方

```bash
pip install numpy pandas matplotlib yfinance
python options_strategy_backtest.py
```

結果は研究メモであり、取引判断には使えません。
