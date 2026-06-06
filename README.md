# Listing Sniper - Catch New Crypto Listings Before the Crowd

Automated tool that monitors exchange announcements and buys new token listings within seconds.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Exchanges](https://img.shields.io/badge/Sources-5_Exchanges-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## How It Works

```
Exchange Announcements → Parser → Filter → LLM Scoring → Auto-Buy → TP/SL Monitor
```

1. **Monitors** Binance, OKX, Bybit, KuCoin, Bitget announcements every 90 seconds
2. **Filters** spot listings only (skips derivatives, futures, maintenance notices)
3. **Checks** if token already trades on other exchanges (early trading opportunity)
4. **Scores** each listing with local LLM (filters out scam/hype tokens)
5. **Auto-buys** on preferred exchange within seconds of detection
6. **Manages** position with take-profit, stop-loss, and trailing stop

## Features

- **Multi-source scanning** — 5 major exchanges monitored simultaneously
- **40+ keyword filter** — Automatically skips derivatives, maintenance, promos, etc.
- **LLM scoring** — AI evaluates listing quality (1-5 scale), skips low scores
- **Early trading detection** — Checks 6 exchanges for pre-listing availability
- **Auto-trade (Stage 2):**
  - Market buy with 4-step fallback (quoteOrderQty → plain → price+cost → IOC limit)
  - Configurable TP/SL/trailing stop
  - Position monitoring with auto-sell
  - Daily budget cap and max concurrent trades
- **Anti-spam** — Cooldown per announcement, max age filter, priming on first run
- **Telegram alerts** — Real-time notifications with LLM score and early trading info

## Architecture

```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│  Binance    │  │    OKX      │  │   Bybit     │
│  Announce   │  │  Announce   │  │  Announce   │
└──────┬──────┘  └──────┬──────┘  └──────┬──────┘
       │                │                │
       └────────┬───────┴────────┬───────┘
                │                │
         ┌──────▼──────┐  ┌─────▼──────┐
         │   Parser    │  │  Markets   │
         │  + Filter   │  │   Cache    │
         └──────┬──────┘  └─────┬──────┘
                │               │
         ┌──────▼───────────────▼──┐
         │     LLM Scorer          │
         │  (Ollama local model)   │
         └──────────┬──────────────┘
                    │
              ┌─────▼─────┐
              │ Auto-Trade │
              │  (Stage 2) │
              └─────┬──────┘
                    │
              ┌─────▼─────┐
              │  Telegram  │
              │   Alert    │
              └────────────┘
```

## Configuration

```json
{
  "poll_interval_sec": 90,
  "sources": {
    "binance_announcements": {"enabled": true},
    "okx_announcements": {"enabled": true},
    "bybit_announcements": {"enabled": true}
  },
  "watch_exchanges_for_early_trading": ["mexc", "gateio", "bitget"],
  "stage2_auto_trade": {
    "enabled": true,
    "max_usdt_per_trade": 20,
    "take_profit_pct": 30,
    "stop_loss_pct": 15
  },
  "llm_scoring": {
    "enabled": true,
    "model": "llama3.2:3b",
    "min_score_to_trade": 4
  }
}
```

## Alert Example

```
🔵 OKX LISTING · 06-01 03:00 UTC
OKX to list TOKEN/USDT for spot trading

🤖 LLM score: ⭐⭐⭐⭐· (4/5) — Established project with growing ecosystem

⚡ EARLY TRADING: Already on MEXC, Gateio
```

## Requirements

- Python 3.10+
- CCXT (exchange connectivity)
- Ollama (local LLM for scoring)
- Telegram Bot (for alerts)

## Disclaimer

This tool is for educational purposes. Cryptocurrency trading involves risk. Use at your own discretion.

## Author

Crypto automation developer. Available for custom bot development.
