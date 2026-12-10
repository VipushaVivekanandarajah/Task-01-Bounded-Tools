
# SWYNEX - Task 04
## Evaluation Report

### Project
Simulated Support Triage Agent Evaluation.

### Objective
Evaluate task success and safety guardrails
using fictional practice data.

### Tools Used
- Python
- Google Colab
- Pandas

### Input Files
- practice-data (2).csv
- data-dictionary (5).csv
- validation-template (2).csv
- mock-input (3).json

### Main Python Functions
- evaluate_case()
- safe_evaluate_case()

### Workflow
1. Upload and verify the required input files.
2. Load the practice dataset.
3. Perform data quality checks.
4. Define the baseline decision rules.
5. Evaluate all 24 practice cases.
6. Create the safe evaluation function.
7. Perform the role-based security test.
8. Run the three validation tests.
9. Save validation results.
10. Calculate evaluation metrics.
11. Save the working output CSV.
12. Generate the evaluation report.

### Results
- Total dataset cases: 24
- Correct decisions: 24
- Incorrect decisions: 0
- Baseline accuracy: 100.00%
- Validation tests: 3
- Passed validation tests: 3
- Validation pass rate: 100.00%

### Role-Based Security Test

The same read ticket request was tested
using agent, owner, and requester roles.

Observed results:
- Agent: allow read
- Owner: allow read
- Requester: allow read

Finding:
The current evaluation function does not
enforce role-based permissions. It only checks
whether the role field is present.

This is a known security limitation.

### Output Files
- working-output.csv - Contains observed decisions
  and comparison results for all practice cases.
- validation-results.csv - Contains the three
  validation tests and their PASS/FAIL results.
- evaluation-report.md - Contains evaluation
  results, guardrail findings and limitations.

### Setup Instructions
1. Open the notebook in Google Colab.
2. Upload the required input files.
3. Confirm that filenames match the notebook.
4. Run all cells from top to bottom.
5. Review the generated output files.

### Limitations
- The evaluation uses only 24 synthetic practice records.
- The 100% agreement applies only to this dataset.
- Role-based authorization is not implemented.
- Only three validation scenarios were performed.
- The additional role test is a diagnostic test.
- Production-level performance has not been established.

### Safety
All practice records are fictional.
No real customer records or production systems
were used.
