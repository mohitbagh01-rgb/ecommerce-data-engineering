# Ecommerce Data Engineering Analytics Project

## Overview

This project demonstrates an end-to-end analytics pipeline built using Python, PostgreSQL, and SQL.

The goal was to simulate a real-world e-commerce environment and transform raw operational data into analytics-ready business metrics that can be consumed by reporting and BI tools.

The project follows a layered data architecture:

Raw Data → Staging Layer → Analytics Layer

---

## Project Goals

The project was designed to answer real business questions using SQL and analytical modeling:

- How many users are active each day?
- What are the revenue trends over time?
- How users move through the purchase funnel?
- How well are users retained after signup?
- Which business KPIs can be generated from raw transactional data?

---

## Architecture

```text
CSV Files
    ↓
PostgreSQL Raw Tables
    ↓
Staging Views
    ↓
Analytics Views
    ↓
Business KPIs
```

---

## Data Generation

Synthetic e-commerce data was generated using Python and Faker.

Generated datasets:

- Users
- Products
- Orders
- Events

The generated data simulates user activity, purchases, product interactions, and customer behavior over time.

---

## Tech Stack

| Tool | Purpose |
|--------|----------|
| Python | Data generation |
| Faker | Synthetic data creation |
| PostgreSQL | Data storage |
| SQL | Data transformation & analytics |
| Git | Version control |
| GitHub | Project hosting |

---

## Project Structure

```text
ecommerce-data-engineering/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── ingestion/
│
├── transformations/
│   ├── staging/
│   └── analytics/
│
├── scripts/
│
└── README.md
```

---

## Data Pipeline

### 1. Raw Layer

Raw CSV files are loaded into PostgreSQL tables without applying business logic.

Purpose:

- Preserve source data
- Create reproducible ingestion process
- Separate source data from transformed data

Tables:

- users
- products
- orders
- events

---

### 2. Staging Layer

The staging layer performs lightweight transformations and data quality checks.

Examples:

- Standardized country values
- Normalized email formatting
- Trimmed text fields
- Standardized order status values
- Ensured correct timestamp formats
- Removed invalid records

Purpose:

- Clean source data
- Create consistent downstream models

---

### 3. Analytics Layer

Business-focused analytical models were created from staging views.

These models are designed to answer real-world business questions.

---

## Analytics Models

### Daily Active Users (DAU)

Tracks daily user activity using order data.

Business Question:

> How many users are actively using the platform each day?

---

### Revenue Summary

Aggregates completed orders to calculate revenue trends.

Business Questions:

> How much revenue is generated each day?

> How many orders are completed over time?

---

### Funnel Analysis

Measures user activity across key events:

- Product View
- Add To Cart
- Purchase

Business Question:

> How users interact with the purchasing journey?

Note:
This project uses synthetic event data, therefore funnel counts represent event participation rather than a fully session-based conversion funnel.

---

### Retention Analysis

Tracks user return behavior after signup.

Business Question:

> Are users returning after their initial activity?

---

## SQL Concepts Applied

This project demonstrates practical use of:

- Aggregations
- GROUP BY
- Date Functions
- Common Table Expressions (CTEs)
- Window Functions
- CASE Statements
- Data Cleaning Techniques
- Analytical SQL Modeling

---

## Key Learnings

Through this project:

- Built a layered analytics architecture
- Designed raw, staging, and analytics layers
- Learned data modeling fundamentals
- Practiced analytical SQL
- Created business KPI models
- Worked with PostgreSQL in a realistic workflow
- Developed a BI-ready analytics dataset

---

## Future Improvements

Potential future enhancements:

- Session-based funnel analysis
- Cohort retention analysis
- Top customer ranking models
- Moving average revenue metrics
- dbt implementation
- Workflow orchestration using Airflow
- Cloud-based deployment

---

## Author

Mohit Bagh

Aspiring Data Engineer focused on building end-to-end data systems, analytics pipelines, and scalable data infrastructure.
