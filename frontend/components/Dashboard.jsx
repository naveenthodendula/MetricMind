"use client";

import KPICards from "./KPICards";
import RegionChart from "./RegionChart";
import MonthlyChart from "./MonthlyChart";
import CategoryPie from "./CategoryPie";
import TopCustomers from "./TopCustomers";
import AIAssistant from "./AIAssistant";

export default function Dashboard({
  metrics,
  regions,
  monthlySales,
  categoryData,
  customers,
}) {
  return (
    <main className="min-h-screen bg-slate-100">

      {/* ================= HEADER ================= */}

      <section className="bg-gradient-to-r from-blue-700 via-blue-600 to-indigo-700 text-white shadow-lg">

        <div className="max-w-7xl mx-auto px-8 py-10">

          <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between">

            <div>

              <h1 className="text-5xl font-extrabold tracking-tight">
                📊 MetricMind
              </h1>

              <p className="mt-3 text-lg text-blue-100">
                AI-Powered Semantic Business Intelligence Dashboard
              </p>

            </div>

            <div className="mt-6 lg:mt-0">

              <div className="bg-white/10 backdrop-blur-md rounded-xl px-6 py-4">

                <p className="text-sm uppercase tracking-widest text-blue-100">
                  Status
                </p>

                <h2 className="text-2xl font-bold mt-1">
                  Connected
                </h2>

                <p className="text-sm text-blue-100 mt-1">
                  FastAPI Backend
                </p>

              </div>

            </div>

          </div>

        </div>

      </section>

      {/* ================= CONTENT ================= */}

      <div className="max-w-7xl mx-auto px-8 py-10">

        {/* KPI Cards */}

        <KPICards metrics={metrics} />

        {/* Charts */}

        <div className="grid grid-cols-1 xl:grid-cols-2 gap-8 mt-10">

          <div className="bg-white rounded-2xl shadow-lg p-6">

            <h2 className="text-2xl font-bold mb-5">
              Sales by Region
            </h2>

            <RegionChart data={regions} />

          </div>

          <div className="bg-white rounded-2xl shadow-lg p-6">

            <h2 className="text-2xl font-bold mb-5">
              Monthly Sales Trend
            </h2>

            <MonthlyChart data={monthlySales} />

          </div>

        </div>

        {/* Pie + Table */}

        <div className="grid grid-cols-1 xl:grid-cols-2 gap-8 mt-10">

          <div className="bg-white rounded-2xl shadow-lg p-6">

            <h2 className="text-2xl font-bold mb-5">
              Sales by Category
            </h2>

            <CategoryPie data={categoryData} />

          </div>

          <div className="bg-white rounded-2xl shadow-lg p-6">

            <h2 className="text-2xl font-bold mb-5">
              Top Customers
            </h2>

            <TopCustomers customers={customers} />

          </div>

        </div>

        {/* AI Assistant */}

        <div className="mt-10">

          <AIAssistant />

        </div>

      </div>

      {/* ================= FOOTER ================= */}

      <footer className="border-t bg-white mt-16">

        <div className="max-w-7xl mx-auto px-8 py-6 flex flex-col md:flex-row justify-between items-center">

          <div>

            <h2 className="font-bold text-lg">
              MetricMind
            </h2>

            <p className="text-gray-500 text-sm">
              Enterprise AI Business Intelligence Platform
            </p>

          </div>

          <div className="mt-4 md:mt-0 text-sm text-gray-500">

            Built with

            <span className="font-semibold text-blue-600">
              {" "}Next.js
            </span>

            {" "}•{" "}

            <span className="font-semibold text-green-600">
              FastAPI
            </span>

            {" "}•{" "}

            <span className="font-semibold text-purple-600">
              LangChain
            </span>

          </div>

        </div>

      </footer>

    </main>
  );
}