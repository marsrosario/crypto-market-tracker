import argparse
import json
import math
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

COINS = {"bitcoin": "Bitcoin", "ethereum": "Ethereum", "solana": "Solana"}

def parse_coin(coin_id, payload):
    price = float(payload["priceUsd"])
    if not math.isfinite(price) or price < 0:
        raise ValueError("Invalid price")
    return {"id": coin_id, "name": COINS[coin_id], "symbol": str(payload["symbol"]), "price": price}

def fetch_snapshot():
    key = os.environ.get("MIMO_CRYPTO_CRAZE_API_KEY")
    if not key:
        raise ValueError("Set MIMO_CRYPTO_CRAZE_API_KEY in your local environment first")
    coins = []
    for coin_id in COINS:
        request = Request(f"https://crypto-craze.mimo.dev/api/coins/{coin_id}", headers={"api-key": key})
        with urlopen(request, timeout=10) as response:
            coins.append(parse_coin(coin_id, json.load(response)))
    return {"mode": "snapshot", "captured_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"), "coins": coins}


def build(data, output=None):
    template = Path(__file__).with_name("template.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    target = Path(output) if output else Path(__file__).with_name("index.html")
    target.write_text(template.replace("__DATA__", payload), encoding="utf-8")
    return target

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true", help="Fetch a snapshot using your own API access")
    args = parser.parse_args()
    if args.live:
        try:
            print(build(fetch_snapshot(), Path(__file__).with_name("live_snapshot.html")))
        except Exception:
            raise SystemExit("Snapshot failed: check API access, network and response format. Demo remains unchanged.")
    else:
        print(build(json.loads(Path(__file__).with_name("sample_data.json").read_text())))
