"""Run the Otodom Scraper & Price Drop Monitor on Apify and print the results.

Usage:
    pip install apify-client
    export APIFY_TOKEN=your_token
    python examples/run.py
"""
import json
import os
from pathlib import Path

from apify_client import ApifyClient

ACTOR_ID = "webdoc/otodom-deal-monitor"


def main() -> None:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set the APIFY_TOKEN environment variable first.")

    run_input = json.loads((Path(__file__).parent / "input.json").read_text(encoding="utf-8"))
    client = ApifyClient(token)

    run = client.actor(ACTOR_ID).call(run_input=run_input)
    if run is None:
        raise SystemExit("The run did not start.")

    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    print(f"{len(items)} listings")
    for item in items:
        print(
            item.get("changeType", ""),
            item.get("price"),
            item.get("pricePerM2"),
            item.get("discountVsMedianPct"),
            item.get("url"),
            sep=" | ",
        )


if __name__ == "__main__":
    main()
