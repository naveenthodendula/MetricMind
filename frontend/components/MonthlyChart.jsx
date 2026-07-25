"use client";

import {
  ResponsiveContainer,
  LineChart,
  Line,
  CartesianGrid,
  XAxis,
  YAxis,
  Tooltip,
} from "recharts";

export default function MonthlyChart({ data }) {
  return (
    <ResponsiveContainer width="100%" height={350}>
      <LineChart data={data}>
        <CartesianGrid strokeDasharray="3 3" />

        <XAxis dataKey="Month" />

        <YAxis />

        <Tooltip />

        <Line
          type="monotone"
          dataKey="Sales"
          stroke="#2563eb"
          strokeWidth={4}
        />
      </LineChart>
    </ResponsiveContainer>
  );
}