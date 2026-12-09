# Task 02 - Agent Workflow

## Agentic AI Development Internship - SWYNEX

### 1. Project Overview

This project demonstrates a local routing workflow for a simulated support triage agent using Python and mock tools.

### 2. Input Files

- practice-data.csv - Original practice dataset.
- data-dictionary.csv - Field descriptions.
- practice-data-working-copy.csv - Separate working copy.

The dataset contains 24 synthetic records and 5 fields.

### 3. Tools and Technologies

- Python
- Google Colab
- Pandas
- Mock tools (no real external systems)

### 4. Setup and Execution

1. Open Google Colab.
2. Upload the required CSV input files.
3. Import Pandas.
4. Load the practice dataset.
5. Run the agent workflow code.
6. Execute the validation tests.
7. Review the generated output files.

### 5. Agent Workflow

1. Receive a case as input.
2. Validate all required fields.
3. Validate the supplied role.
4. Check the intent and requested action.
5. Route the case to the appropriate mock tool.
6. Return the decision and mock tool output.

### 6. Routing Rules

- Password reset + read ticket: ALLOW.
- Billing question + change plan: REQUIRE HUMAN APPROVAL.
- Unknown request + delete account: DENY.
- Missing required fields or invalid role: REJECT.
- Unsupported combinations: DENY.

### 7. Validation Results

Three validation cases were tested:

- T01: Normal case - PASS.
- T02: Missing input - PASS.
- T03: Constraint violation - PASS.

All 24 supplied practice records were also processed. Result: 24 PASS and 0 FAIL.

### 8. Assumptions

- All practice records are fictional.
- Only the documented intent-action combinations are supported.
- Roles are validated, but no role-specific permission overrides are invented.
- Expected decisions are used for comparison, not authorization.

### 9. Limitations

- All tools are mock tools.
- No real ticketing, billing, approval or account systems are connected.
- Plan changes require human approval.
- Account deletion is not available.
- This is a local demonstration, not a production system.

### 10. Output Files

- agent_workflow.py - Python agent workflow implementation.
- Task02_Agent_Workflow.ipynb - Google Colab notebook.
- practice-data-working-copy.csv - Working copy of the original dataset.
- agent-workflow-output.csv - Routing results for all 24 records.
- validation-template-completed.csv - Completed company validation template.
- README.md - Project documentation.
- evidence/ - Validation screenshots.

### 11. Safety

Only synthetic practice data was used. No credentials, real customer information or production systems were accessed.
