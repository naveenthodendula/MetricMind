"use client";

import { useEffect, useState } from "react";
import axios from "axios";
import Dashboard from "@/components/Dashboard";

const API = "http://127.0.0.1:8000";

export default function Home() {
  const [loading, setLoading] = useState(true);

  const [metrics, setMetrics] = useState(null);
  const [regions, setRegions] = useState([]);
  const [monthlySales, setMonthlySales] = useState([]);
  const [categoryData, setCategoryData] = useState([]);
  const [customers, setCustomers] = useState([]);

  useEffect(() => {
    async function fetchData() {
      try {
        const [
          metricsRes,
          regionRes,
          monthlyRes,
          categoryRes,
          customerRes,
        ] = await Promise.all([
          axios.get(`${API}/metrics`),
          axios.get(`${API}/analytics/sales-by-region`),
          axios.get(`${API}/analytics/monthly-sales`),
          axios.get(`${API}/analytics/sales-by-category`),
          axios.get(`${API}/analytics/top-customers`),
        ]);

        setMetrics(metricsRes.data);
        setRegions(regionRes.data);
        setMonthlySales(monthlyRes.data);
        setCategoryData(categoryRes.data);
        setCustomers(customerRes.data);
      } catch (err) {
        console.error(err);
      }

      setLoading(false);
    }

    fetchData();
  }, []);

  if (loading) {
    return (
      <main className="min-h-screen flex items-center justify-center bg-slate-100">
        <div className="text-center">
          <h1 className="text-4xl font-bold text-blue-600">
            MetricMind
          </h1>

          <p className="mt-4 text-gray-500 animate-pulse">
            Loading dashboard...
          </p>
        </div>
      </main>
    );
  }

  return (
    <Dashboard
      metrics={metrics}
      regions={regions}
      monthlySales={monthlySales}
      categoryData={categoryData}
      customers={customers}
    />
  );
}