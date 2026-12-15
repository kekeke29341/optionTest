# 原資産だけで見るストラドルの代理計算

上場オプションの板を取る関数と、日次終値の絶対リターンを複利にする関数です。後者はストラドルの方向（上下どちらでも増える）だけを真似しています。権利行使価格もインプライドボラティリティも使いません。

## 構成

```
options/chain.py     満期ごとのコールとプット。import しただけでは通信しない
options/proxy.py     終値の系列を受け取り、代理の資産曲線を返す
options/__main__.py  一つのティッカーを表示する
tests/               絶対リターンの複利
```

## 使い方

```bash
pip install -r requirements.txt
pytest
python -m options --ticker SPY --start 2023-01-01 --end 2024-01-01
```

板が必要なら `options.chain.option_chain("SPY")` を呼んでください。
