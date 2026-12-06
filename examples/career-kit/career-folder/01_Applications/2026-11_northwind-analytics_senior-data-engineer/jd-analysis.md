# JD analysis: Senior Data Engineer at Northwind Analytics

_Analysed 2026-11-03. Source: pasted text (job-spec.md)._

## Summary
**What they actually want**: A senior engineer who can own a dbt and Airflow batch platform on BigQuery, keep it tested and affordable, and bring two mid-level engineers on.
**Seniority**: Senior
**Reporting line**: not stated
**Team size**: six (data platform team)
**Location and work mode**: Leeds; hybrid, two days in the office
**Compensation**: not stated
**Specific qualification asked for**: no

## Must-haves (weighted)

| Weight | Requirement | Why it matters | Evidence in JD |
|---|---|---|---|
| 10 | dbt (ownership of the project) | Named as the thing the hire owns | "Own our dbt project"; "dbt and Airflow experience. Essential." |
| 10 | Airflow-orchestrated batch pipelines in Python and SQL | Core daily work | First responsibility; "Strong Python and SQL" |
| 9 | BigQuery reliability and cost | Stated responsibility; BigQuery preferred | "Improve the reliability and cost of our BigQuery warehouse" |
| 8 | Data testing | Named twice, as practice and standard | "tests and documentation"; "A habit of testing data" |
| 8 | Mentoring | Two named reports to mentor | "Mentor two mid-level engineers"; "Experience mentoring" |
| 6 | Data contracts with customers | Single mention, but customer-facing | "agree data contracts with customers" |

## Nice-to-haves

| Weight | Requirement | Notes |
|---|---|---|
| 5 | Streaming (Kafka or Pub/Sub) | Listed under nice to have |
| 4 | Terraform or infrastructure as code | Listed under nice to have |
| 3 | Retail or forecasting interest | Listed under nice to have |

## Keywords for ATS

- dbt
- Airflow
- BigQuery
- data testing
- batch pipelines
- data contracts
- mentor
- Python
- SQL

## Seniority signals
- Title: Senior Data Engineer
- True level: Senior individual contributor with informal leadership
- Evidence: owns the dbt project; mentors two engineers; no direct reports or budget mentioned

## Cultural signals
- Values calm operations: "calm on-call", rota one week in eight
- Values writing: "We care about clear writing"

## Red flags
- None obvious. Salary not stated is worth asking about early.

## What is not in the JD
- Reporting line and who sets priorities
- Data volumes and current warehouse spend

## Tailoring angles
1. **Lead with the dbt pipeline rebuild**: direct evidence for both weight-10 must-haves.
2. **Bring the data-testing work forward**: 180 tests in CI answers a weight-8 must-have with a number.
3. **Frame the warehouse cost work as expected, not realised**: it matches the cost responsibility but has not landed yet.
4. **De-emphasise the PostgreSQL years**: keep the Snowflake migration as warehouse evidence.

## Cover letter hook candidates
1. Finance at the current employer now gets figures by 7am instead of midday; Northwind's customers also need numbers each morning.
2. Testing data, not just code: the CI tests introduced at the current employer.

## Open questions for the user
- Was the 2024 streaming prototype used beyond hack week? It would bear on the streaming nice-to-have.
