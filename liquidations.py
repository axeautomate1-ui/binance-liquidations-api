"""Binance futures liquidations in your terminal. Standard library only, no API key.

python liquidations.py BTCUSDT
python liquidations.py BTCUSDT --json
"""
import json
import sys
import urllib.error
import urllib.request

API = "https://perpguard.com/api/binance/liquidations/"


def get(symbol):
    req = urllib.request.Request(API + symbol.upper(), headers={"User-Agent": "binance-liquidations-api"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    try:
        d = get(args[0] if args else "BTCUSDT")
    except urllib.error.HTTPError as e:
        sys.exit("Unknown symbol, use one like BTCUSDT" if e.code == 404 else f"HTTP {e.code}, try again in a minute")
    if "--json" in sys.argv:
        print(json.dumps(d, indent=2))
        return
    print(f"{d['symbol']}  {d['updated']}  (USDT)")
    for name, w in d["windows"].items():
        print(f"  {name:>4}  longs {w['long']:>16,.0f}   shorts {w['short']:>16,.0f}   {w['orders']:,} orders")
    print("Largest in 24 hours:")
    for o in d["largest_24h"][:5]:
        print(f"  {o['time']}  {o['side']:<5}  {o['price']:>12}  {o['value']:>14,.0f}")
    print(d["page"])


if __name__ == "__main__":
    main()
