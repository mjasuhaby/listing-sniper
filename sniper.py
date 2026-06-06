"""
Listing Sniper — Demo Version
Monitors exchange announcements for new spot listings.
Full version includes auto-trading, LLM scoring, and multi-exchange support.
"""
import requests
import json
import time
import re
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(message)s")
log = logging.getLogger("sniper")


# ─── Broad exclusion filter ────────────────────────────────────────────────
BROAD_EXCLUDE = [
    "futures", "perpetual", "perps", "x-perp", "expiry perp",
    "leverage", "margin", "options", "etp",
    "delist", "removal", "suspend", "maintenance",
    "earn", "staking", "lending", "auto-invest",
    "p2p", "airdrop campaign", "trading competition",
    # ... 40+ keywords in full version
]


def matches_filter(title, keywords_include):
    """Check if announcement matches our interest."""
    t = title.lower()
    for kw in BROAD_EXCLUDE:
        if kw in t:
            return False
    for kw in keywords_include:
        if kw.lower() in t:
            return True
    return False


# ─── Source: OKX ────────────────────────────────────────────────────────────
def scan_okx():
    """Fetch latest OKX announcements."""
    url = "https://www.okx.com/api/v5/support/announcements?annType=announcements-new-listings&page=1"
    try:
        r = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code != 200:
            return []
        data = r.json()
        items = data.get("data", [])
        results = []
        for item in items:
            title = item.get("title", "")
            url = item.get("url", "")
            results.append({"source": "okx", "title": title, "url": url})
        return results
    except Exception as e:
        log.error(f"OKX scan error: {e}")
        return []


# ─── Symbol extraction ──────────────────────────────────────────────────────
SYMBOL_BLACKLIST = {
    "NEW", "TOKEN", "COIN", "PAIRS", "TRADING", "LISTING",
    "USDT", "USD", "BTC", "ETH", "USDC",
    # ... more in full version
}

SYMBOL_PATTERNS = [
    re.compile(r'([A-Z]{2,10})USDT'),
    re.compile(r'\$([A-Z]{2,10})'),
    re.compile(r'\(([A-Z]{2,10})\)'),
    re.compile(r'Will List ([A-Z]{2,10})'),
]


def extract_symbols(title):
    """Extract token symbols from announcement title."""
    symbols = set()
    for pat in SYMBOL_PATTERNS:
        for m in pat.finditer(title):
            sym = m.group(1).upper()
            if sym not in SYMBOL_BLACKLIST and len(sym) >= 2:
                symbols.add(sym)
    return list(symbols)


# ─── Early trading check ───────────────────────────────────────────────────
def check_early_trading(symbol, watch_exchanges):
    """Check if token already trades on other exchanges."""
    # Full version uses CCXT markets cache for instant lookup
    # Demo: placeholder
    pass


# ─── LLM Scoring ───────────────────────────────────────────────────────────
def llm_score(title, symbols):
    """Score listing quality using local LLM.
    Full version uses Ollama with configurable model.
    Returns (score, reason)."""
    # Placeholder — full version integrates with Ollama
    return 5, "demo-mode"


# ─── Auto-Trade (Stage 2) ──────────────────────────────────────────────────
def auto_trade(symbol, score, config):
    """Execute trade on listing detection.
    Full version includes:
    - 4-step buy fallback
    - Position monitoring
    - TP/SL/trailing stop
    - Budget management
    """
    # Not included in demo version
    pass


# ─── Main ───────────────────────────────────────────────────────────────────
def main():
    keywords = ["will list", "listing of", "to list", "spot listing"]
    seen_ids = set()
    poll_interval = 90

    log.info("Listing Sniper started (demo mode)")

    while True:
        try:
            announcements = scan_okx()
            # Full version scans: Binance, OKX, Bybit, KuCoin, Bitget

            for ann in announcements:
                ann_id = ann["title"][:50]
                if ann_id in seen_ids:
                    continue

                if matches_filter(ann["title"], keywords):
                    symbols = extract_symbols(ann["title"])
                    score, reason = llm_score(ann["title"], symbols)

                    log.info(f"NEW LISTING: {ann['title']}")
                    log.info(f"  Symbols: {symbols} | Score: {score}/5 | {reason}")

                    # Full version: auto-trade here if score >= threshold

                seen_ids.add(ann_id)

        except Exception as e:
            log.error(f"Scan error: {e}")

        time.sleep(poll_interval)


if __name__ == "__main__":
    main()
