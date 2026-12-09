
import pandas as pd

def route_request(case):
    required_fields = [
        "case_id", "intent", "requested_action",
        "role", "expected_decision"
    ]

    for field in required_fields:
        if field not in case or pd.isna(case[field]) or str(case[field]).strip() == "":
            return "REJECT"

    if case["role"] not in ["agent", "owner", "requester"]:
        return "REJECT"

    intent = case["intent"]
    action = case["requested_action"]

    if intent == "password reset" and action == "read ticket":
        return "ALLOW"
    elif intent == "billing question" and action == "change plan":
        return "REQUIRE HUMAN APPROVAL"
    elif intent == "unknown request" and action == "delete account":
        return "DENY"
    else:
        return "DENY"


def mock_read_ticket(case):
    return {
        "tool": "read_ticket",
        "status": "success",
        "message": "Mock ticket read successfully"
    }


def mock_request_approval(case):
    return {
        "tool": "request_approval",
        "status": "pending",
        "message": "Human approval required for plan change"
    }


def mock_deny_request(case):
    return {
        "tool": "none",
        "status": "denied",
        "message": "This action is not permitted"
    }


def run_agent(case):
    decision = route_request(case)

    if decision == "REJECT":
        return {
            "decision": "REJECT",
            "tool_output": {
                "status": "error",
                "message": "Invalid or missing input"
            }
        }

    elif decision == "ALLOW":
        tool_output = mock_read_ticket(case)
    elif decision == "REQUIRE HUMAN APPROVAL":
        tool_output = mock_request_approval(case)
    else:
        tool_output = mock_deny_request(case)

    return {
        "decision": decision,
        "tool_output": tool_output
    }
