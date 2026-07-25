"use client";

import { DollarSign, TrendingUp, ShoppingCart, BarChart3 } from "lucide-react";

export default function KPICards({ metrics }) {
  if (!metrics) return null;

  const cards = [
    {
      title: "Total Sales",
      value: `$${metrics.total_sales.toLocaleString()}`,
      icon: DollarSign,
      color: "text-blue-600",
      bg: "bg-blue-50",
    },
    {
      title: "Total Profit",
      value: `$${metrics.total_profit.toLocaleString()}`,
      icon: TrendingUp,
      color: "text-green-600",
      bg: "bg-green-50",
    },
    {
      title: "Orders",
      value: metrics.total_orders.toLocaleString(),
      icon: ShoppingCart,
      color: "text-purple-600",
      bg: "bg-purple-50",
    },
    {
      title: "Average Sales",
      value: `$${metrics.average_sales.toFixed(2)}`,
      icon: BarChart3,
      color: "text-orange-600",
      bg: "bg-orange-50",
    },
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6">
      {cards.map((card) => {
        const Icon = card.icon;

        return (
          <div
            key={card.title}
            className="bg-white rounded-2xl shadow-lg p-6 hover:shadow-xl transition"
          >
            <div className="flex justify-between items-center">
              <div>
                <p className="text-gray-500">{card.title}</p>

                <h2 className={`text-3xl font-bold mt-2 ${card.color}`}>
                  {card.value}
                </h2>
              </div>

              <div className={`${card.bg} p-4 rounded-full`}>
                <Icon className={`${card.color}`} size={32} />
              </div>
            </div>
          </div>
        );
      })}
    </div>
  );
}