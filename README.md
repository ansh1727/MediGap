# MediGap
An end-to-end healthcare data engineering platform for identifying district-level healthcare infrastructure gaps, resource inequality and service availability across India.
# MediGap — Healthcare Resource Inequality Platform

## Project Overview

MediGap is an end-to-end data engineering platform designed to identify district-level healthcare infrastructure gaps, resource inequality and healthcare service availability across India using government datasets.

The project aims to transform raw healthcare data into reliable, actionable insights through scalable batch and streaming data pipelines.

## Business Problem

Healthcare resources are not distributed equally across all districts. Differences in population, hospital infrastructure, medical staff and service availability can create significant healthcare accessibility challenges.

MediGap aims to identify these gaps through data-driven analysis.

## Project Objectives

- Integrate healthcare datasets from multiple government sources.
- Build scalable batch and streaming data pipelines.
- Implement Medallion Architecture.
- Identify healthcare infrastructure and staffing shortages.
- Measure district-level healthcare resource inequality.
- Implement automated data quality checks.
- Develop interactive healthcare analytics dashboards.
- Enable pipeline monitoring and orchestration.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Data Analysis | Pandas, NumPy |
| Big Data Processing | Apache Spark, PySpark |
| Data Platform | Databricks |
| Data Storage | Delta Lake, Unity Catalog |
| Cloud | AWS S3, IAM |
| Streaming | Apache Kafka, Spark Structured Streaming |
| Orchestration | Apache Airflow |
| Containerization | Docker |
| Visualization | Databricks SQL, Streamlit |
| Testing | Pytest |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |
| Operating System | Linux |

## Planned Architecture

```text
Government Healthcare Data Sources
              |
              v
       Raw Data Storage
              |
              v
       Bronze Delta Layer
              |
              v
       Silver Delta Layer
              |
              v
        Gold Delta Layer
              |
              v
    Healthcare Analytics Dashboard
```

Supporting components:

- Kafka and Spark Structured Streaming
- Airflow orchestration
- Data quality and pipeline monitoring
- Automated testing and CI/CD

## Planned Data Sources

- Ministry of Health and Family Welfare (MoHFW)
- Health Management Information System (HMIS)
- Census of India
- Open Government Data Platform India
- Ministry of Statistics and Programme Implementation
- Local Government Directory

Final datasets will be selected after evaluating availability, granularity, quality and usage permissions.

Historical analysis will use real government datasets. Simulated data will be used separately to demonstrate streaming capabilities.

## Medallion Architecture

| Layer | Responsibility |
|---|---|
| Bronze | Raw data ingestion |
| Silver | Cleaning, validation and integration |
| Gold | Business KPIs and healthcare analytics |
| Monitoring | Audit logs, errors and data quality |

## Planned Business KPIs

- Doctors per 10,000 population
- Hospital beds per 10,000 population
- Healthcare facility density
- Medical staffing shortage
- Infrastructure availability
- District-level resource inequality
- Healthcare resource gap score
- Historical healthcare resource trends

## Planned Repository Structure

```text
MediGap/
├── notebooks/
│   ├── 01_setup/
│   ├── 02_bronze/
│   ├── 03_silver/
│   ├── 04_gold/
│   ├── 05_streaming/
│   ├── 06_monitoring/
│   ├── 07_analytics/
│   └── 08_testing/
├── dags/
├── streaming/
├── dashboard/
├── tests/
├── docs/
├── .github/workflows/
├── .gitignore
└── README.md
```

## Expected Business Impact

- Identify underserved districts.
- Support healthcare resource allocation decisions.
- Highlight infrastructure and staffing shortages.
- Improve visibility into healthcare resource distribution.
- Support evidence-based healthcare planning.

## Development Status

**Status: Under Development**

- [x] Business problem and project scope
- [x] Architecture design
- [x] Databricks workspace setup
- [x] Unity Catalog configuration
- [x] Medallion schema creation
- [x] Raw data volume creation
- [x] Notebook structure
- [ ] Government dataset acquisition
- [ ] Bronze ingestion pipeline
- [ ] Silver transformation pipeline
- [ ] Gold analytical layer
- [ ] AWS integration
- [ ] Real-time streaming
- [ ] Pipeline orchestration
- [ ] Data quality and testing
- [ ] CI/CD automation
- [ ] Healthcare analytics dashboard

## Author

**Ansh Pathak**

Data Engineering | Big Data | Python | SQL | Databricks | Cloud Computing
