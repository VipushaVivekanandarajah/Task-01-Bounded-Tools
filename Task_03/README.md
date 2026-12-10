# Task 03 - Support Triage Agent Testing

## Project Overview
This project tests a simulated support triage agent using the supplied practice dataset.

## Input Files
- practice-data.csv
- data-dictionary.csv
- validation-template.csv

## Output Files
- practice-data-working-copy.csv
- working-output.csv
- validation-results.csv

## Testing
The baseline agent was tested using:
- Normal inputs
- Missing and invalid inputs
- Unauthorized-action scenarios
- Simulated tool failures
- Approval workflow

The baseline agent uses simplified action-based rules and does not independently verify user roles. The approval workflow was tested using a simulated approval flag. Tool failures were also simulated; no real support tools were connected.

## Results
The baseline agent matched the expected decisions for all 24 supplied practice-data records (24/24, 100% match rate).

This result applies only to the supplied dataset and does not demonstrate complete role-based permission enforcement or guarantee security in a production environment.

## Assumptions
- The baseline decision rules were reconstructed using the expected decisions in the supplied dataset.
- The supplied practice dataset was used for testing.
- Approval was represented using a simulated Boolean flag.
- Tool failure was simulated using a mock tool.

## Limitations
- The baseline uses simplified action-based rules.
- It does not implement full role-specific permission enforcement.
- It does not connect to real support tools.
- Tool failure and approval workflows were simulated.
- Results are limited to the supplied practice dataset and test cases.

## Environment
- Python
- Google Colab
- Pandas
