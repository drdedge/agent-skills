# Alex Example: experience vault

> The source of truth for my CVs. Raw and specific. Later sessions win. Fictional person, for the career-kit example.

---

## 1. Personal and contact

- Email: alex@example.com
- Phone: 01632 960000
- Based in Manchester, UK.

## 2. Career at a glance [public]

- 2023 to present: Senior Data Engineer, Contoso Retail (promoted from Data Engineer in April 2025)
- 2019 to 2023: Data Engineer, Fabrikam Logistics
- 2019: BSc Mathematics, University of Exampleton

## 3. Career narrative

Moved from Fabrikam to Contoso for a larger warehouse and a team that owned its own pipelines end to end.

## 4. Roles

### 4.1 Senior Data Engineer - Contoso Retail [public]

#### Overview (factual)
Joined May 2023 as Data Engineer; promoted to Senior Data Engineer in April 2025. Team of five data engineers. Python, SQL, dbt and Airflow on BigQuery. Manchester, hybrid.

#### Impact / deliverable (factual)
- Rebuilt the nightly sales pipeline as incremental dbt models (see section 5).
- Introduced data tests in CI: 180 dbt tests now run on every pull request.
- Mentor two junior engineers; run the fortnightly modelling review.

#### CV wording
Senior data engineer running the retail sales pipeline and the team's modelling standards.

### 4.2 Data Engineer - Fabrikam Logistics [public]

#### Overview (factual)
September 2019 to April 2023. Built batch pipelines in Python and SQL on PostgreSQL, later moved to Snowflake. Leeds.

#### Impact / deliverable (factual)
- Migrated 60 reporting tables from PostgreSQL to Snowflake over six months in 2021, with no missed daily report.
- Wrote the delivery-times dashboard used by the depot managers.

#### CV wording
Moved the reporting estate to Snowflake without a missed daily report.

## 5. Projects

### Project - Tidewater sales pipeline rebuild (Contoso Retail)

#### Overview (factual)
Internal codename "Tidewater", confidential. Rebuilt the nightly sales pipeline as incremental dbt models, with one other engineer, March to June 2025.

#### Impact / deliverable (factual)
Live since June 2025 for the 40-person finance team. Nightly run time fell from about 6 hours to 50 minutes (realised, measured from Airflow logs).

#### CV wording
Rebuilt the nightly sales pipeline so finance has figures by 7am instead of midday.

## 6. Skills and tools [public]

- Languages: Python, SQL
- Data: dbt, Airflow, BigQuery, Snowflake, PostgreSQL
- Practice: data modelling, data testing, code review, mentoring

## 7. Education [public]

### BSc Mathematics - University of Exampleton
2016 to 2019. Upper second.

## 8. Certifications and training

- Cloud data warehouse course, 2022 (private: not worth listing publicly)

## 11. Interview stories

### Story - The migration weekend
Situation: Snowflake cut-over clashed with quarter end. Task: no missed report. Action: ran both systems in parallel for two weeks and compared row counts daily. Result: no missed report.

## 12. References and relationships

- Former manager at Fabrikam, happy to be a referee.

## 13. Side projects

### Project - Open bus-times loader [public]
A small open-source Python tool that loads published bus timetable files into DuckDB so they can be queried with SQL. About 30 stars.

## 14. Things I do not want to do

- No on-call rotas more than one week in six.

## 15. Job-search log

- November 2026: looking at senior data engineering roles in the North of England.

## Session: 2026-10-20 - Cost work and open questions

_Captured 2026-10-20. Warehouse cost work at Contoso Retail._

### Project - Warehouse cost review (Contoso Retail) [private]

**Overview**
Reviewed BigQuery slot usage and partitioned the three largest tables, September to October 2026.

**Impact / deliverable**
Expected saving of about 20% of the annual warehouse bill, estimated from the first month's billing; not yet realised.

**CV wording**
Partitioned the largest warehouse tables; expected to cut the annual bill by about a fifth.

### Clarification 2026-10-20 - mentoring
Mentor two junior engineers (not three, as said in an earlier draft).

### Open questions (2026-10-20)
- Was the streaming prototype (Kafka, 2024) ever used outside the hack week? Unresolved.
