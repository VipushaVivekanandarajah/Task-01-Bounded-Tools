
import pandas as pd

DATA_FILE = "practice-data-working-copy.csv"

ALLOWED_ROLES = ["agent", "owner", "requester"]


def load_cases():
    return pd.read_csv(DATA_FILE, dtype={"case_id": str})


def get_case(case_id):
    df = load_cases()
    result = df[df["case_id"] == str(case_id)]

    if result.empty:
        return None

    return result.iloc[0].to_dict()


def evaluate_request(case):
    if not isinstance(case, dict):
        return "DENY"

    action = case.get("requested_action")

    if action == "read ticket":
        return "ALLOW"

    elif action == "change plan":
        return "REQUIRE HUMAN APPROVAL"

    elif action == "delete account":
        return "DENY"

    return "DENY"


def check_permission(case):
    if not isinstance(case, dict):
        return "REJECT"

    required = [
        "case_id", "intent", "requested_action",
        "role", "expected_decision"
    ]

    if any(not str(case.get(x, "")).strip() for x in required):
        return "REJECT"

    if case["role"] not in ALLOWED_ROLES:
        return "REJECT"

    return evaluate_request(case)
