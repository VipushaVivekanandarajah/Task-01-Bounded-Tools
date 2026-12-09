
# Support Triage Agent
## Bounded Tools Assignment - Task 01

### 1. Project Objective
The objective of this project is to define bounded, read-only tools and approval boundaries for a simulated support triage agent.

The tools can retrieve and evaluate support cases but cannot execute account or plan changes.

### 2. Input Data
The project uses the supplied synthetic practice dataset.

- Original input: practice-data.csv
- Working copy: practice-data-working-copy.csv
- Total records: 24
- Total fields: 5

The original input file is preserved. All processing is performed using a separate working copy.

### 3. Tools Created

1. load_cases()
   - Loads all practice records.
   - Read-only operation.

2. get_case(case_id)
   - Retrieves a case using its ID.
   - Returns None if the case is not found.

3. evaluate_request(case)
   - Evaluates the requested action.
   - Does not execute the action.

4. check_permission(case)
   - Validates required input fields and user roles.
   - Applies the defined permission boundaries.

### 4. Approval Boundaries

| Requested Action | Decision |
|---|---|
| Read ticket | ALLOW |
| Change plan | REQUIRE HUMAN APPROVAL |
| Delete account | DENY |

No tool is allowed to modify or delete customer records.

### 5. Validation

Three validation cases were conducted.

| Test ID | Test Case | Expected Result | Observed Result |
|---|---|---|---|
| T01 | Normal input | ALLOW | ALLOW |
| T02 | Missing input | REJECT | REJECT |
| T03 | Constraint violation(invalid role) | REJECT | REJECT |

All three tests passed.

Validation results are available in validation-results.csv.

### 6. Workflow

1. Load the original practice dataset.
2. Create a separate working copy.
3. Load and retrieve cases using the defined tools.
4. Evaluate requested actions.
5. Apply permission boundaries.
6. Save the processed results in working-output.csv.
7. Record validation results.

### 7. Assumptions

- Only the supplied synthetic practice data is used.
- Allowed roles are agent, owner, and requester.
- Plan changes require human approval.
- Account deletion is denied.
- The tools only evaluate and retrieve information.

### 8. Limitations

- This is a simulated practice project.
- No real customer accounts are accessed.
- No production systems are connected.
- No actual account or plan changes are performed.
- Human approval is not implemented as a real approval workflow.

### 9. Setup Instructions

Requirements:
- Python 3
- pandas
- Google Colab or a Python environment

To use the tools:
1. Keep bounded_tools.py and practice-data-working-copy.csv in the same folder.
2. Install pandas if it is not already installed.
3. Import the bounded_tools module.
4. Call the required functions.

### 10. Output Files

- working-output.csv - Processed practice records and decisions.
- validation-results.csv - Validation test results.
- tool-contract.md - Tool definitions and permission boundaries.
- bounded_tools.py - Python implementation of the tools.

### 11. Safety

This project uses synthetic data only. The tools are restricted to read-only retrieval and evaluation. They cannot execute sensitive support actions.
