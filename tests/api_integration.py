"""Run manually with python tests/api_integration.py. Creates one synthetic lead."""
import json
import subprocess
import sys
from getpass import getpass
from pathlib import Path

import requests
from pycognito import Cognito

TERRAFORM = Path(__file__).resolve().parents[1] / "terraform"
INQUIRY = ("I am looking for an apartment in Mannheim. "
           "My budget is €350,000 and I would like to buy within 3 months.")
EXPECTED = {
    "location": "Mannheim",
    "budget": 350000,
    "timeline_months": 3,
    "score": 100,
    "missing_information": [],
}


def output(name):
    return subprocess.check_output(
        ["terraform", "output", "-raw", name], cwd=TERRAFORM, text=True
    ).strip()


def main():
    pool = output("cognito_user_pool_id")
    client = output("cognito_client_id")
    url = output("api_url").rstrip("/") + "/analyze"
    user = Cognito(pool, client, username="testuser")
    user.authenticate(password=getpass("Cognito password for testuser: "))
    if not user.access_token:
        raise SystemExit("No access token received.")
    print("Cognito login successful.")

    response = requests.post(
        url, json={"inquiry": INQUIRY},
        headers={"Authorization": f"Bearer {user.access_token}"},
        timeout=30, allow_redirects=False,
    )
    print("POST /analyze -> HTTP", response.status_code)
    if response.status_code != 200:
        raise SystemExit("Unexpected HTTP status.")
    result = response.json()
    if not isinstance(result, dict) or not result.get("lead_id"):
        raise SystemExit("Missing lead_id in API response.")
    for field, expected in EXPECTED.items():
        if result.get(field) != expected:
            raise SystemExit(f"Unexpected API value for {field}.")
        print(f"{field}: {expected}")
    print("API response verified. Checking DynamoDB with local AWS CLI credentials...")

    # The local developer account reads the test item. Lambda only needs PutItem.
    key = {"lead_id": {"S": result["lead_id"]}}
    record = json.loads(subprocess.check_output([
        "aws", "dynamodb", "get-item", "--table-name", "real-estate-leads",
        "--key", json.dumps(key), "--consistent-read",
        "--region", pool.split("_")[0], "--output", "json", "--no-cli-pager"
    ], text=True) or "{}").get("Item", {})
    if record.get("lead_id") != key["lead_id"]:
        raise SystemExit("Lead not found in DynamoDB.")
    for field, expected in EXPECTED.items():
        value = record.get(field, {})
        if isinstance(expected, int):
            matches = float(value.get("N", "nan")) == expected
        elif isinstance(expected, list):
            matches = value.get("L") == expected
        else:
            matches = value.get("S") == expected
        if not matches:
            raise SystemExit(f"Unexpected DynamoDB value for {field}.")
    print("PASS: DynamoDB item matches the API response.")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        # Keep authentication details out of terminal screenshots.
        sys.exit(f"Integration test stopped: {type(error).__name__}")
