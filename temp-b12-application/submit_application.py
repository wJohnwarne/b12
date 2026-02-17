#!/usr/bin/env python3
"""
B12 application submission script.
POSTs canonical JSON to B12 with HMAC-SHA256 signature.
Edit application-data.json for name, email, resume_link.
repository_link and action_run_link are set by CI (or env) when this runs in GitHub Actions.
"""

import json
import hmac
import hashlib
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

# Constants from B12 instructions
SUBMISSION_URL = "https://b12.io/apply/submission"
SIGNING_SECRET = "hello-there-from-b12"
SIGNING_SECRET_BYTES = SIGNING_SECRET.encode("utf-8")


def load_application_data() -> dict:
    """Load name, email, resume_link from application-data.json next to this script."""
    script_dir = Path(__file__).resolve().parent
    data_path = script_dir / "application-data.json"
    if not data_path.exists():
        sys.exit(f"Missing {data_path}. Create it with keys: name, email, resume_link.")
    with open(data_path, encoding="utf-8") as f:
        data = json.load(f)
    for key in ("name", "email", "resume_link"):
        if not data.get(key):
            sys.exit(f"application-data.json must set '{key}' (non-empty).")
    return data


def get_repo_and_run_links() -> tuple[str, str]:
    """Get repository_link and action_run_link from env (set by GitHub Actions)."""
    # GitHub provides these; other forges can set REPOSITORY_LINK and ACTION_RUN_LINK
    server = os.environ.get("GITHUB_SERVER_URL", "").rstrip("/")
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    run_id = os.environ.get("GITHUB_RUN_ID", "")
    if server and repo and run_id:
        repository_link = f"{server}/{repo}"
        action_run_link = f"{server}/{repo}/actions/runs/{run_id}"
        return repository_link, action_run_link
    # Allow explicit env override for local or other CI
    repo_link = os.environ.get("REPOSITORY_LINK")
    run_link = os.environ.get("ACTION_RUN_LINK")
    if repo_link and run_link:
        return repo_link, run_link
    sys.exit(
        "Set REPOSITORY_LINK and ACTION_RUN_LINK (or run in GitHub Actions so GITHUB_* are set)."
    )


def build_payload(app_data: dict, repository_link: str, action_run_link: str) -> dict:
    """Build payload with ISO 8601 timestamp and all required keys (alphabetically)."""
    return {
        "action_run_link": action_run_link,
        "email": app_data["email"],
        "name": app_data["name"],
        "repository_link": repository_link,
        "resume_link": app_data["resume_link"],
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z",
    }


def canonical_json(payload: dict) -> bytes:
    """Serialize as compact, sorted keys, UTF-8 (no extra whitespace)."""
    return json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")


def compute_signature(body: bytes) -> str:
    """HMAC-SHA256 of body with signing secret; return 'sha256={hex}'."""
    digest = hmac.new(
        SIGNING_SECRET_BYTES,
        body,
        hashlib.sha256,
    ).hexdigest()
    return f"sha256={digest}"


def main() -> None:
    app_data = load_application_data()
    repository_link, action_run_link = get_repo_and_run_links()
    payload = build_payload(app_data, repository_link, action_run_link)
    body = canonical_json(payload)
    signature = compute_signature(body)

    # Print payload so you can review what is being submitted (visible in CI log)
    print("--- Data used for this submission (review before copying receipt) ---")
    for key, value in payload.items():
        print(f"  {key}: {value}")
    print("---------------------------------------------------------------------")

    req = Request(
        SUBMISSION_URL,
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "X-Signature-256": signature,
        },
    )
    try:
        with urlopen(req) as resp:
            if resp.status != 200:
                sys.exit(f"Unexpected status {resp.status}")
            raw = resp.read().decode("utf-8")
    except HTTPError as e:
        sys.exit(f"HTTP error {e.code}: {e.read().decode('utf-8', errors='replace')}")
    except URLError as e:
        sys.exit(f"Request failed: {e.reason}")

    try:
        out = json.loads(raw)
    except json.JSONDecodeError:
        sys.exit(f"Invalid JSON response: {raw}")

    receipt = out.get("receipt") if out.get("success") else None
    if not receipt:
        sys.exit(f"Response missing success/receipt: {out}")

    print("")
    print("Submission receipt (copy this into the application form):")
    print(receipt)


if __name__ == "__main__":
    main()
