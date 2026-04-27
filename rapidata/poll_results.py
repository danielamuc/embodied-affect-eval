"""Poll both Rapidata orders until they're complete, then dump raw results to JSON.

Reads order IDs from rapidata/submitted_orders.json.
Dumps raw results to rapidata/results_raw/{naive,body_felt}.json.

Run: py rapidata/poll_results.py
"""

import json
import os
import sys
import time
from pathlib import Path

from dotenv import load_dotenv
from rapidata import RapidataClient

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

RECORD_PATH = ROOT / "rapidata" / "submitted_orders.json"
RESULTS_DIR = ROOT / "rapidata" / "results_raw"
POLL_INTERVAL_SECONDS = 60  # check status every minute


def main() -> None:
    record = json.loads(RECORD_PATH.read_text(encoding="utf-8"))
    client = RapidataClient(
        client_id=os.environ["RAPIDATA_CLIENT_ID"],
        client_secret=os.environ["RAPIDATA_CLIENT_SECRET"],
    )

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    targets = [
        ("naive", record["naive"]["order_id"]),
        ("body_felt", record["body_felt"]["order_id"]),
    ]

    pending = {name: oid for name, oid in targets}
    print(f"Polling {len(pending)} orders. Interval: {POLL_INTERVAL_SECONDS}s.")

    while pending:
        for name in list(pending.keys()):
            oid = pending[name]
            try:
                order = client.order.get_order_by_id(oid)
                status = order.get_status()
                print(f"  [{name}] order={oid} status={status}", flush=True)

                if str(status).lower() in {"completed", "complete", "finished", "done"}:
                    results = order.get_results()
                    out = RESULTS_DIR / f"{name}.json"
                    out.write_text(
                        json.dumps(results, indent=2, default=str, ensure_ascii=False),
                        encoding="utf-8",
                    )
                    print(f"    -> dumped to {out.relative_to(ROOT)}", flush=True)
                    del pending[name]
            except Exception as e:
                print(f"  [{name}] poll error: {type(e).__name__}: {e}", flush=True)

        if pending:
            time.sleep(POLL_INTERVAL_SECONDS)

    print("\nAll orders complete. Raw results in", RESULTS_DIR.relative_to(ROOT))


if __name__ == "__main__":
    main()
