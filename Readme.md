# Ecommerce Data Engineering Analytics Project

## Overview

This project demonstrates an end-to-end analytics pipeline for an e-commerce platform using PostgreSQL, SQL, Python, and Power BI.

The pipeline includes:
- data ingestion
- staging transformations
- analytics modeling
- business KPI generation
- dashboard visualization

---

## Architecture

CSV Files → PostgreSQL → Staging Layer → Analytics Layer → Power BI

![Architecture](architecture.png)

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Data generation |
| PostgreSQL | Data warehouse |
| SQL | Transformations & analytics |
| Power BI | Dashboard visualization |

---

## Business Problems Solved

- Daily Active Users (DAU)
- Revenue Trends
- Funnel Analysis
- Retention Analysis

---

## Analytics Models

### Daily Active Users
Tracks unique active users per day.

### Revenue Summary
Tracks completed order revenue trends.

### Funnel Analysis
Analyzes user journey from product view to purchase.

### Retention Analysis
Measures user return behavior after signup.

---

## Project Structure

```text
ecommerce-data-engineering/
├── dashboards/
├── data/
├── ingestion/
├── transformations/
├── notebooks/
├── scripts/
└── README.md