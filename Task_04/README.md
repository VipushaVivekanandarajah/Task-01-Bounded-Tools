# Task 04 – Agent Evaluation Report

## Project Overview
This task evaluates a simulated Support Triage Agent using the supplied synthetic practice dataset. The evaluation focuses on decision accuracy, input validation, safe handling of unsupported requests, and basic role-related security observations.

## Dataset
- **Input file:** `practice-data.csv`
- **Number of records:** 24
- **Fields:** `case_id`, `intent`, `requested_action`, `role`, `expected_decision`
- **Data type:** Synthetic practice data

## Evaluation Workflow
1. Load and inspect the practice dataset.
2. Check for missing values and duplicate records.
3. Define bounded decision rules.
4. Evaluate all 24 practice cases.
5. Implement safe input validation.
6. Run validation tests.
7. Perform a role-based diagnostic test.
8. Compare expected and observed decisions.
9. Generate evaluation results and report files.

## Evaluation Results

| Metric | Result |
|---|---:|
| Total cases evaluated | 24 |
| Correct decisions | 24 |
| Incorrect decisions | 0 |
| Agreement on practice dataset | 100% |
| Validation tests | 3 |
| Validation tests passed | 3 |
| Validation pass rate | 100% |

**Note:** The 100% agreement applies only to the supplied synthetic practice dataset. It does not establish production-level accuracy.

## Validation Tests
Three validation cases were tested:

- **T01 – Normal input:** A supported read-ticket request returned `allow read`.
- **T02 – Missing input:** An empty intent returned `reject: missing input`.
- **T03 – Unsupported action:** An unsupported delete-account request returned `deny: unsupported action`.

All three validation tests passed.

## Role-Based Security Finding
A diagnostic test checked the same read-ticket action with three roles: `agent`, `owner`, and `requester`.

All three returned `allow read`.

This indicates that the current implementation checks whether the role field is present but does not enforce role-specific permissions. Role-based authorization requires further improvement.

## Limitations
- The evaluation uses a small synthetic dataset containing 24 records.
- The decision rules cover only the supplied practice scenarios.
- Role-specific permissions are not enforced.
- Results do not demonstrate readiness for real-world or production use.

## Deliverables
- `SWYNEX_Task_04_Evaluation.ipynb` – Evaluation notebook
- `working-output.csv` – Evaluation output
- `validation-results.csv` – Validation test results
- `evaluation-report.md` – Detailed evaluation report
- `README.md` – Task documentation

## Tools and Technologies
- Python
- Google Colab
- Pandas

## Conclusion
The simulated Support Triage Agent achieved 100% agreement on the 24 supplied practice cases, and all three validation tests passed. However, role-based authorization is not enforced in the current implementation. Further testing and security improvements are required before considering real-world use.
