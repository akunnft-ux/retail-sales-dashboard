# 🏬 Retail Sales Dashboard

End-to-end retail analytics pipeline yang berjalan di Docker.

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

2. Tambahkan dataset

Taruh file CSV ke:

data/walmart.csv

3. Jalankan

docker compose up --build

4. Buka browser

http://localhost:8501

Project Structure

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
    
🤖 Automated Insights
Dashboard secara otomatis menghasilkan insight seperti:

Holiday impact terhadap sales
Top performing store
Trend 4 minggu terakhir
Korelasi sales dengan faktor ekonomi

