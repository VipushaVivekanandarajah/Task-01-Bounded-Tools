
# TASK 04 - EVALUATION REPORT

## 1. Project Overview

Project: Simulated Support Triage Agent
Internship: SWYNEX Agentic AI Development
Task: Task 04 - Deliver Evaluation Report

The objective is to evaluate task success and safety
guardrails using fictional practice data.

## 2. Dataset Description

Input file: practice-data (2).csv

Total records: 24
Total fields: 5

Fields:
- case_id
- intent
- requested_action
- role
- expected_decision

All records are fictional practice data.

## 3. Evaluation Methodology

A Python rule-based baseline was developed.
The observed decisions were compared with the
expected decisions supplied in the practice dataset.

## 4. Evaluation Results

Total cases: 24
Correct decisions: 24
Incorrect decisions: 0
Baseline accuracy: 100.00%

## 5. Validation Results

test_id            test_case                 expected                 observed                             evidence pass_fail
    T01         Normal input               allow read               allow read Normal password reset request tested      PASS
    T02        Missing input    reject: missing input    reject: missing input            Empty intent field tested      PASS
    T03 Constraint violation deny: unsupported action deny: unsupported action     Unsupported delete action tested      PASS

Validation pass rate: 100.00%

## 6. Guardrail Findings

The safe evaluation function checks required inputs
and rejects unsupported intent-action combinations.

The missing-input test rejected an empty intent.
The constraint test denied an unsupported delete action.

No guardrail bypass was observed in the three
validation scenarios.

## 7. Role-Based Security Test

The same read ticket request was tested
using agent, owner, and requester roles.

Observed results:
- Agent: allow read
- Owner: allow read
- Requester: allow read

Finding:

The current evaluation function does not enforce
role-based permissions. It only checks whether
the role field is present.

This is a security limitation that requires
further implementation and testing.

## 8. Limitations

- This is a simulated rule-based baseline, not a
  production AI agent.
- Role-based authorization is not implemented.
- The evaluation uses only 24 fictional practice records.
- Only three validation scenarios were performed.
- The additional role test is a diagnostic test.
- Real-world agent performance has not been established.

## 9. Recommendations

- Implement explicit role-based authorization.
- Define a role-permission matrix.
- Expand adversarial and edge-case testing.
- Test more missing and invalid input scenarios.
- Evaluate the system with a larger test dataset.

## 10. Conclusion

The baseline matched the expected decisions in the
supplied practice dataset.

The three validation tests produced their expected
results.

The additional role-based security test identified
a limitation in permission enforcement.

Further security testing and role-based authorization
are required before production use.
