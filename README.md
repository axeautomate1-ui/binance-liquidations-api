# binance-liquidations-api

**Binance futures liquidations as JSON, for every USDT perpetual. Free, no API key.** With a terminal client and a one-file dashboard.

- Live dashboard: **[axeautomate1-ui.github.io/binance-liquidations-api](https://axeautomate1-ui.github.io/binance-liquidations-api/)** (add `?s=BTCUSDT,ETHUSDT,DOGEUSDT` to choose contracts)
- Documentation: **[perpguard.com/binance-liquidations-api](https://perpguard.com/binance-liquidations-api)**

Binance no longer serves market-wide liquidation history (`GET /fapi/v1/allForceOrders` returns 404); it only publishes a live WebSocket stream. PerpGuard has recorded that stream since 3 December 2026 and serves it here.

```
curl https://perpguard.com/api/binance/liquidations/BTCUSDT
```

| Endpoint | Returns |
|---|---|
| `/api/binance/liquidations/{SYMBOL}` | longs and shorts liquidated over 1h, 4h, 24h and since the start, 48 hourly totals, the 10 largest orders of the day, the 20 latest |
| `/api/binance/liquidations` | the whole market over 24 hours, contract by contract |
| `/api/binance/liquidations/days` | the finished days on record |
| `/api/binance/liquidations/YYYY-MM-DD` | one finished UTC day |

CORS is enabled, so it works from a web page. Values are in USDT, times in UTC.

## Terminal

```
$ python liquidations.py DIAUSDT
DIAUSDT  2026-12-23T12:00:41Z  (USDT)
    1h  longs           73,267   shorts          140,446   155 orders
    4h  longs          354,111   shorts          620,311   645 orders
   24h  longs          483,648   shorts        1,118,949   1,005 orders
   all  longs          544,486   shorts        1,120,380   1,141 orders
Largest in 24 hours:
  2026-12-23T06:58:52Z  short     0.2243101          21,437
  2026-12-23T10:08:49Z  short     0.1868902          10,440
  2026-12-23T06:53:38Z  short     0.1963843          10,364
  2026-12-23T10:39:22Z  short     0.1892202          10,336
  2026-12-23T10:08:48Z  short     0.1850912          10,233
https://perpguard.com/binance-liquidations/DIAUSDT
```

Python 3.8+, standard library only. Add `--json` for the raw answer.

## Dashboard

Download `dashboard.html`, open it in a browser. No build, no server.

## Good to know

- A **long** liquidation is a forced sale, a **short** liquidation a forced buy.
- Binance's stream sends at most one liquidation per contract per second, so the real total is higher during violent moves. This is true of every source built on it.
- Figures refresh every 60 seconds: one call per minute and per contract is enough.
- Use is free; please show a link to [perpguard.com](https://perpguard.com) next to the data.

## Rather get a message than poll?

Send `/watch BTCUSDT` to [@PerpGuard_Bot](https://t.me/PerpGuard_Bot) on Telegram: free message when that contract's liquidations spike.

Related: [daily dataset (CSV, JSON)](https://github.com/axeautomate1-ui/binance-futures-liquidations-daily) · [liquidation map](https://github.com/axeautomate1-ui/binance-liquidation-map) · [liquidation alert](https://github.com/axeautomate1-ui/binance-liquidation-alert)

MIT for the code. Not affiliated with Binance. Not financial advice.
