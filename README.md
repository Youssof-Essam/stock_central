# 📈 stock_central

A modular project to handle data ingestion, orchestration, and API services for stock‑related data.

## 🗂️ Project Structure

```
stock_central/
├─ airflow/
├─ ingest_api/
├─ main_api/
├─ docker-compose.yaml
└─ README.md
```

## 📌 Directory Overview

### 🔹 airflow/
Contains Apache Airflow DAGs that orchestrate stock data pipelines.

### 🔹 ingest_api/
A microservice responsible for fetching and normalizing raw stock data from external sources.

### 🔹 main_api/
The primary API that serves processed stock data to clients.

### 🔹 docker-compose.yaml
Runs all services together locally using Docker.

## 🔁 High-Level Flow

1. Airflow schedules and triggers pipelines  
2. Pipelines call ingest_api to fetch stock data  
3. Data is processed and stored  
4. main_api exposes the data via REST endpoints  

## 🚀 Getting Started

```bash
git clone https://github.com/Youssof-Essam/stock_central.git
docker compose up
```
