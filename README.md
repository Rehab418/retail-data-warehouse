# Retail Data Warehouse & ETL Pipeline

An end-to-end retail data engineering project built with **Python, Pandas, and PostgreSQL**. This project implements an ETL pipeline to ingest retail datasets and organizes the data into a dimensional data warehouse using a **Fact Constellation (Galaxy Schema)** model.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [ETL Pipeline](#etl-pipeline)
- [Data Warehouse Design](#data-warehouse-design)
- [Repository Structure](#repository-structure)
- [Key Concepts](#key-concepts)
- [Future Improvements](#future-improvements)
- [Disclaimer](#disclaimer)

## Project Overview

The project focuses on building a structured analytical data foundation from retail source datasets.

It covers data extraction and transformation using Python, loading data into PostgreSQL, and designing a dimensional data warehouse that supports SQL-based analytical workloads.

## Architecture

```text
CSV Source Datasets
        |
        v
Python ETL Pipeline
 Extract → Transform → Load
        |
        v
PostgreSQL
        |
        v
Dimensional Data Warehouse
  Fact Constellation
        |
        v
SQL Analytics
```

## Tech Stack

- Python
- Pandas
- PostgreSQL
- SQL
- Git & GitHub

## ETL Pipeline

The pipeline is organized into three stages:

### Extract

- Read retail source datasets from CSV files.
- Load datasets into Pandas DataFrames.

### Transform

- Prepare and transform source datasets for database loading.
- Organize data into structured DataFrames.

### Load

- Load transformed datasets into PostgreSQL.
- Prepare the relational data for warehouse modeling.

## Data Warehouse Design

The warehouse follows a **Fact Constellation (Galaxy Schema)** approach, with multiple fact tables sharing conformed dimensions while maintaining distinct grains.

### Fact Tables

| Table | Grain | Description |
|---|---|---|
| `fact_sales` | Store × Department × Date | Captures weekly sales measures |
| `fact_store_features` | Store × Date | Captures store-level contextual and economic measurements |

### Dimension Tables

| Table | Description |
|---|---|
| `dim_store` | Store attributes |
| `dim_department` | Department identifiers |
| `dim_date` | Date-related attributes |

### Modeling Principles

- Fact tables are designed around distinct business grains.
- Store and Date dimensions are shared across fact tables.
- Surrogate keys are used for dimensional relationships.
- Relationships support referential integrity.

## Repository Structure

```text
retail-data-warehouse/
│
├── ETL/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── __init__.py
│
├── Data/                 # Local source datasets (not tracked)
├── .gitignore
├── main.py
├── README.md
└── Retail_Data_Warehouse_Fact_Table_Design.docx
```

## Key Concepts

- ETL Pipeline Development
- Python Data Processing
- PostgreSQL
- Dimensional Modeling
- Fact and Dimension Tables
- Fact Constellation / Galaxy Schema
- Grain Definition
- Surrogate Keys
- Data Profiling and Validation

## Future Improvements

- Automated data quality testing
- Incremental loading strategies
- Logging and exception handling
- Pipeline orchestration with Apache Airflow
- Automated testing
- SQL analytical query development

## Project Purpose

This project was developed as a hands-on portfolio project to apply Python-based ETL development, PostgreSQL data loading, and dimensional data warehouse modeling.

## Disclaimer

This project is intended for educational and portfolio purposes. Dataset attribution and usage terms should be reviewed before redistributing source data.
