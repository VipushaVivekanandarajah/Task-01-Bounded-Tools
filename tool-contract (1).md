
# Tool Contract
## Simulated Support Triage Agent

### 1. Project Purpose
To define bounded, read-only tools for a
simulated support triage agent.

### 2. Tool Definitions

#### Tool 1: load_cases()
Purpose: Load all practice records.

Input: None

Output: List of case records.

Permission: Read-only.

Restriction: Cannot modify or delete records.

#### Tool 2: get_case(case_id)
Purpose: Retrieve one case using its ID.

Input: case_id

Output: Case details or None if case is not found.

Permission: Read-only.

Restriction: Cannot modify case information.

#### Tool 3: evaluate_request(case)
Purpose: Evaluate a support request.

Input: Case information.

Output: ALLOW, REQUIRE HUMAN APPROVAL, DENY.

Permission: Read-only evaluation.

Restriction: Cannot execute requested actions.

#### Tool 4: check_permission(case)
Purpose: Check the permission boundary.

Input: Case information.

Output: ALLOW, REQUIRE HUMAN APPROVAL, DENY.

Permission: Read-only.

Restriction: Cannot perform account or plan changes.

### 3. Approval Boundaries

Read ticket: ALLOW

Change plan: REQUIRE HUMAN APPROVAL

Delete account: DENY

### 4. Safety Rules

- No real customer data.
- No production access.
- No account modifications.
- No automatic plan changes.
- No account deletion.
- Human approval is required for plan changes.

### 5. Limitations

This is a simulated practice project.
It does not connect to real support systems.
