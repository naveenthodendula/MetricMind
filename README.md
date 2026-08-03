# 📊 MetricMind – Enterprise AI Business Intelligence Platform

<p align="center">

AI-powered Business Intelligence platform built with **FastAPI**, **Next.js**, **MySQL**, and **LangChain** that enables interactive dashboard analytics and governed AI-driven business insights.

</p>

---

# 🚀 Overview

MetricMind is an enterprise-inspired Business Intelligence platform that combines traditional analytics dashboards with an AI Business Assistant capable of answering business questions using natural language.

Unlike conventional AI chatbots, MetricMind follows a **governed analytics approach**:

- ✅ No AI-generated SQL
- ✅ No database modification
- ✅ Governed Semantic Layer
- ✅ Transparent AI reasoning
- ✅ Enterprise-grade guardrails

The AI assistant only uses approved business metrics and analytics services, ensuring every response is accurate, explainable, and secure.

---

# ✨ Features

## 📈 Interactive Business Dashboard

- Total Sales KPI
- Total Profit KPI
- Total Orders KPI
- Average Sales KPI

---

## 📊 Interactive Analytics

- Sales by Region
- Monthly Sales Trend
- Sales by Category
- Top 10 Customers

---

## 🤖 AI Business Assistant

Ask business questions naturally such as:

- What are the total sales?
- What is the total profit?
- How many orders are there?
- Who is the top customer?
- Which region has the highest sales?
- Which category has the highest sales?
- Which month has the highest sales?
- Analyze business performance

---

## 🧠 Enterprise Business Analysis

The AI can perform a complete governed business analysis including:

- Overall KPIs
- Regional Performance
- Category Performance
- Top Region
- Top Category
- Executive Business Summary

---

## 📖 Governed Semantic Layer

Every business metric is defined using a governed semantic layer.

Each metric includes:

- Business Name
- Description
- Formula
- Business Definition

Example:

```
Metric:
Total Sales

Formula:
SUM(Sales)

Business Definition:
Total revenue generated from all recorded sales.
```

---

## 🔍 AI Transparency

MetricMind exposes the complete reasoning process.

Users can inspect:

- ✅ AI Summary
- ✅ Analysis Process
- ✅ API Call
- ✅ Semantic Definitions

This makes every AI response explainable instead of acting like a black box.

---

## 🔒 Enterprise Guardrails

MetricMind blocks:

- SQL Generation
- SQL Execution
- Database Modification
- Non-Business Questions

Examples:

❌ DROP TABLE

❌ DELETE FROM

❌ UPDATE

❌ SELECT *

---

# 🏗️ System Architecture

```
                User
                  │
                  ▼
      Next.js + React Dashboard
                  │
          REST API (Axios)
                  │
                  ▼
          FastAPI Backend
                  │
     ┌────────────┼────────────┐
     ▼            ▼            ▼
 Analytics     AI Engine   Semantic Layer
  Service                   (Governed KPIs)
     │            │
     └──────┬─────┘
            ▼
      SQLAlchemy ORM
            │
            ▼
       MySQL Database
```

---

# 🛠️ Tech Stack

## Frontend

- Next.js
- React
- Tailwind CSS
- Recharts
- Axios

---

## Backend

- FastAPI
- SQLAlchemy
- MySQL
- Pydantic

---

## AI

- LangChain
- Rule-Based Intent Detection
- Governed Semantic Layer

---

## Database

- MySQL

---

# 📂 Project Structure

```
MetricMind/

├── backend/
│
│   ├── app/
│   │
│   ├── ai/
│   │      ├── ai_engine.py
│   │      ├── analysis_engine.py
│   │      └── langchain_agent.py
│   │
│   ├── routes/
│   │
│   ├── semantic/
│   │      └── metrics.py
│   │
│   ├── services/
│   │
│   ├── database.py
│   ├── models.py
│   └── main.py
│
├── frontend/
│
│   ├── app/
│   ├── components/
│   │      └── AIAssistant.jsx
│   │
│   └── package.json
│
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/naveenthodendula/MetricMind.git
```

---

## Backend

```bash
cd backend

python -m venv venv

# Windows

venv\Scripts\activate

pip install -r requirements.txt

python -m uvicorn app.main:app --reload
```

Backend

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

Frontend

```
http://localhost:3000
```

---

# 📡 API Endpoints

| Method | Endpoint | Description |
|----------|-----------------------------|------------------------------|
| GET | /metrics | Dashboard KPIs |
| GET | /analytics/sales-by-region | Sales by Region |
| GET | /analytics/monthly-sales | Monthly Sales Trend |
| GET | /analytics/sales-by-category | Sales by Category |
| GET | /analytics/top-customers | Top Customers |
| POST | /ask | AI Business Assistant |
| GET | /semantic/metrics | All Semantic Metrics |
| GET | /semantic/metrics/{metric} | Single Metric Definition |

---

## Example AI Request

```json
{
  "question": "Analyze business performance"
}
```

---

## Example AI Response

```json
{
  "intent":"BUSINESS_ANALYSIS",

  "analysis":{

      "overall_metrics":{},

      "regional_performance":[],

      "category_performance":[],

      "summary":"..."
  }

}
```

---

# 📷 Screenshots

## Dashboard

<img width="928" height="912" alt="Xf337D30TN" src="https://github.com/user-attachments/assets/eb42b5ae-7cdb-48bf-a749-d53f06bafd3f" />


---

## AI Assistant

<img width="1902" height="703" alt="chrome_6doGJZFw3l" src="https://github.com/user-attachments/assets/1921091c-2521-44dc-b833-74dffebb102e" />


---

## Business Analysis

<img width="855" height="844" alt="chrome_csOBdyZ0Bt" src="https://github.com/user-attachments/assets/fadd3a67-0c0c-4530-8be1-81594089e2c4" />


---

## Semantic Layer

<img width="1378" height="684" alt="explorer_iKAfRKGhQN" src="https://github.com/user-attachments/assets/9d230060-ee82-40ac-9a2d-3636f0c00da6" />


---

## Swagger API

<img width="1904" height="972" alt="ovIccQ5q1n" src="https://github.com/user-attachments/assets/981df394-f4c9-4ea0-b923-4eb3fd283d24" />


---

# 🚀 Future Enhancements

- Conversational AI Memory
- Forecasting & Predictive Analytics
- PDF Report Generation
- Role-Based Authentication
- Cloud Deployment
- OpenAI / Llama Integration
- Natural Language Dashboard Generation

---

# 👨‍💻 Author

**Naveen Thodendula**

GitHub

https://github.com/naveenthodendula

LinkedIn

https://www.linkedin.com/in/naveen-thodendula-9797b230b/

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

It helps others discover the project and supports future improvements.

---
