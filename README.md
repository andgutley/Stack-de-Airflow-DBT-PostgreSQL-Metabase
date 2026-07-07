# 📚 Open Library Medallion Data Pipeline

An end-to-end Data Engineering project implementing the **Medallion Architecture** using Docker, PostgreSQL, DBT, Apache Airflow and Metabase.

---

# 🚀 Project Overview

This project extracts book information from the **Open Library API**, stores it in PostgreSQL, transforms the data using DBT, orchestrates the workflow with Apache Airflow and visualizes the results in Metabase.

The project follows the Medallion Architecture:

```
                Open Library API
                       │
                       ▼
            Python Data Ingestion
           (Initial + Continuous)
                       │
                       ▼
                 PostgreSQL (RAW)
                       │
                       ▼
             DBT Staging (Views)
                       │
                       ▼
              DBT Marts (Tables)
                       │
                       ▼
              Apache Airflow DAG
                       │
                       ▼
             Metabase Dashboard
```

---

# 🏗️ Technologies

- Docker
- Docker Compose
- PostgreSQL 16
- Python 3
- DBT (dbt-postgres)
- Apache Airflow
- Adminer
- Metabase
- Open Library REST API

---

# 📂 Project Structure

```
medallion_fase1/
│
├── airflow/
│   ├── dags/
│   ├── logs/
│   └── plugins/
│
├── carga_continuada/
│
├── dbt/
│   ├── models/
│   │   ├── staging/
│   │   └── marts/
│   ├── profiles.yml
│   └── dbt_project.yml
│
├── primera_carga/
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env
└── README.md
```

---

# 📊 Medallion Layers

## RAW

Stores the original data downloaded from the Open Library API.

---

## STAGING

DBT creates **views** to clean and standardize the raw data.

Examples:

- Remove null values
- Rename columns
- Standardize data types

---

## MARTS

DBT creates analytical tables:

- Books by Author
- Books by Language
- Books by Decade

These tables are optimized for analytics and dashboards.

---

# 🔄 Airflow Pipeline

The Airflow DAG executes the following workflow:

```
Continuous Load
        │
        ▼
DBT Staging
        │
        ▼
DBT Tests
        │
        ▼
DBT Marts
```

---

# 📈 Dashboard

Metabase is connected directly to PostgreSQL and visualizes the MARTS layer.

Dashboard includes:

- 👤 Top Authors
- 🌍 Books by Language
- 📅 Books by Decade

---

# ▶️ How to Run

Clone the repository:

```bash
git clone https://github.com/andgutley/Stack-de-Airflow-DBT-PostgreSQL-Metabase.git
```

Go to the project folder:

```bash
cd open-library-medallion-pipeline
```

Start the containers:

```bash
docker compose up -d
```

Run DBT:

```bash
docker compose run --rm dbt run
```

Run DBT tests:

```bash
docker compose run --rm dbt test
```

Open the services:

| Service | URL |
|---------|-----|
| Adminer | http://localhost:8080 |
| Airflow | http://localhost:8081 |
| Metabase | http://localhost:3000 |

---

# 📷 Screenshots
"under construction"

# 🎯 Learning Objectives

This project demonstrates:

- Docker containerization
- PostgreSQL administration
- ETL pipelines
- Medallion Architecture
- DBT transformations
- Data quality testing
- Workflow orchestration with Airflow
- Business Intelligence with Metabase

---

# 👤 Author

Andrea Gutierrez

Data Engineering • Big Data • Machine Learning
