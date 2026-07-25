# 📊 MetricMind – AI-Powered Business Intelligence Dashboard

MetricMind is a full-stack Business Intelligence dashboard that combines interactive analytics with an AI-powered assistant to help users explore sales data using natural language.

Built using **FastAPI**, **Next.js**, **MySQL**, and **SQLAlchemy**, the application provides KPI dashboards, interactive charts, customer analytics, and an intelligent business assistant.

---

## 🚀 Features

### 📈 Interactive Dashboard
- Total Sales
- Total Profit
- Total Orders
- Average Sales

### 📊 Analytics
- Sales by Region
- Sales by Category
- Monthly Sales Trend
- Top 10 Customers

### 🤖 AI Business Assistant
Ask business questions such as:
- What are the total sales?
- What is the total profit?
- How many orders are there?
- Who is the top customer?
- Which region has the highest sales?
- Which category has the highest sales?
- Which month recorded the highest sales?

### 🛡️ Built-in Guardrails
- Blocks SQL injection attempts
- Prevents database modification requests
- Allows only business analytics queries

---

# 🛠️ Tech Stack

### Frontend
- Next.js
- React
- Tailwind CSS
- Recharts
- Axios

### Backend
- FastAPI
- SQLAlchemy
- MySQL
- Pydantic

### AI
- LangChain
- Rule-based Intent Detection
- Prompt Engineering

---

# 📂 Project Structure

```
MetricMind/
│
├── backend/
│   ├── app/
│   │   ├── ai/
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── routes/
│   │   ├── services/
│   │   └── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── package.json
│   └── ...
│
├── README.md
└── .gitignore
```

---

# 📊 Dashboard Modules

## KPI Cards
- Total Sales
- Total Profit
- Total Orders
- Average Sales

## Charts
- Sales by Region (Bar Chart)
- Monthly Sales Trend (Line Chart)
- Sales by Category (Pie Chart)

## Customer Analytics
- Top 10 Customers by Sales

## AI Assistant
Supports natural language business queries with governed responses.

---

# ⚙️ Installation

## Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/MetricMind.git
```

---

## Backend Setup

```bash
cd backend

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend runs at:

```
http://localhost:3000
```

---

# 📡 API Endpoints

## Metrics

```
GET /metrics
```

## Sales by Region

```
GET /analytics/sales-by-region
```

## Sales by Category

```
GET /analytics/sales-by-category
```

## Monthly Sales

```
GET /analytics/monthly-sales
```

## Top Customers

```
GET /analytics/top-customers
```

## AI Assistant

```
POST /ask
```

Example Request

```json
{
  "question": "What are the total sales?"
}
```

---

# 📷 Screenshots

> Add screenshots of your dashboard here.

Suggested screenshots:
- Dashboard Overview
- KPI Cards
- Sales by Region
- Monthly Sales Trend
- Sales by Category
- Top Customers
- AI Assistant

---

# 🎯 Future Improvements

- AI-generated chart recommendations
- Predictive sales forecasting
- Customer segmentation
- Export reports to PDF/Excel
- Role-based authentication
- Cloud deployment

---

# 👨‍💻 Author

**Naveen Thodendula**

GitHub: https://github.com/naveenthodendula

LinkedIn: (https://www.linkedin.com/in/naveen-thodendula-9797b230b/)

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
