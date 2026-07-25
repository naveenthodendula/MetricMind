# 📊 MetricMind – AI-Powered Business Intelligence Dashboard

MetricMind is a full-stack Business Intelligence dashboard that combines interactive analytics with an AI-powered assistant to help users explore sales data using natural language.

Built using **FastAPI**, **Next.js**, **MySQL**, and **SQLAlchemy**, the application provides KPI dashboards, interactive charts, customer analytics, and an intelligent business assistant.

---

# 🚀 Features

### 📈 Dashboard KPIs
- Total Sales
- Total Profit
- Total Orders
- Average Sales

### 📊 Interactive Analytics
- Sales by Region (Bar Chart)
- Monthly Sales Trend (Line Chart)
- Sales by Category (Pie Chart)
- Top 10 Customers

### 🤖 AI Business Assistant

Ask questions like:

- What are the total sales?
- What is the total profit?
- How many orders are there?
- Who is the top customer?
- Which region has the highest sales?
- Which category has the highest sales?
- Which month has the highest sales?

### 🔒 Built-in Guardrails

The AI assistant blocks:
- SQL queries
- Database modification requests
- Non-business analytics questions

---

# 🛠️ Tech Stack

## Frontend
- Next.js
- React
- Tailwind CSS
- Recharts
- Axios

## Backend
- FastAPI
- SQLAlchemy
- MySQL
- Pydantic

## AI
- LangChain
- Rule-based Intent Detection

---

# 📂 Project Structure

```
MetricMind/
│
├── backend/
│   ├── app/
│   │   ├── ai/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── models.py
│   │   ├── database.py
│   │   └── main.py
│   │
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

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/MetricMind.git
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

Backend:

```
http://127.0.0.1:8000
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

Frontend:

```
http://localhost:3000
```

---

# 📡 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/metrics` | Dashboard KPIs |
| GET | `/analytics/sales-by-region` | Sales by Region |
| GET | `/analytics/sales-by-category` | Sales by Category |
| GET | `/analytics/monthly-sales` | Monthly Sales Trend |
| GET | `/analytics/top-customers` | Top 10 Customers |
| POST | `/ask` | AI Business Assistant |

Example Request:

```json
{
  "question": "What are the total sales?"
}
```

---

# 📷 Screenshots

<img width="1902" height="703" alt="chrome_6doGJZFw3l" src="https://github.com/user-attachments/assets/b69ddfa0-6026-48a6-ab87-0f2d40cea63f" />
<img width="1885" height="808" alt="2ttqXNJCDg" src="https://github.com/user-attachments/assets/c9898cb4-0086-45a4-852d-5ac444a32ebf" />
<img width="1894" height="974" alt="Ap5pJ39Q7u" src="https://github.com/user-attachments/assets/1009fba8-047e-4144-8873-ab744d2983e6" />


---

# 👨‍💻 Author

**Naveen Thodendula**

GitHub: https://github.com/naveenthodendula

LinkedIn: https://www.linkedin.com/in/naveen-thodendula-9797b230b/

---

If you found this project useful, consider giving it a ⭐ on GitHub.
