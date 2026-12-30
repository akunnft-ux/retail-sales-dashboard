# 🏬 Retail Sales Dashboard

An end-to-end retail analytics pipeline running in Docker.

## 🛠️ Tech Stack

| Layer | Tools |
|-------|-------|
| Container | Docker & Docker Compose |
| Database | PostgreSQL 15 |
| ETL | Python + Pandas |
| Dashboard | Streamlit + Plotly |

## 🏗️ Architecture
CSV Data
↓
Python ETL (Cleaning & Transform)
↓
PostgreSQL (Data Storage)
↓
Streamlit Dashboard (Visualization)


## 📊 Features

- 📈 Weekly Sales Trend
- 🏬 Top Store Performance
- 🎄 Holiday Impact Analysis
- 🤖 Automated Business Insights
- 🔍 Filter by Store
- 🐳 Full Docker Compose Setup

## ⚙️ Requirements

- Docker
- Docker Compose

## 🚀 How to Run

### 1. Clone repo

```bash
git clone https://github.com/USERNAME/retail-sales-dashboard.git
cd retail-sales-dashboard
```

### 2. Add the dataset

Place the CSV file at:

`data/walmart.csv`

### 3. Run

```bash
docker compose up --build
```

### 4. Open in your browser

`http://localhost:8501`

## Project Structure

```
retail-sales-dashboard/
│
├── docker-compose.yml
├── .env
├── .gitignore
├── README.md
│
├── data/
│   └── walmart.csv
│
├── etl/
│   ├── Dockerfile
│   └── process.py
│
└── dashboard/
    ├── Dockerfile
    └── app.py
```

## 🤖 Automated Insights
The dashboard automatically generates insights such as:

- Holiday impact on sales
- Top performing store
- 4-week trend
- Correlation between sales and economic factors
