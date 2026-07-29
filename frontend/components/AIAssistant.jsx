"use client";

import { useState } from "react";
import axios from "axios";
import { Bot, BarChart3, TrendingUp, MapPin, Package } from "lucide-react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

const API = "http://127.0.0.1:8000";

export default function AIAssistant() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState(null);
  const [loading, setLoading] = useState(false);
  const [showProcess, setShowProcess] = useState(false);
  const [showSemantic, setShowSemantic] = useState(false);

  async function askAI() {
    if (!question.trim()) return;
    setShowProcess(false);

    setLoading(true);
    setAnswer(null);

    try {
      const res = await axios.post(`${API}/ask`, {
        question,
      });

      setAnswer(res.data);
    } catch (err) {
      console.error(err);

      setAnswer({
        explanation: "Unable to connect to AI.",
      });
    }

    setLoading(false);
  }

  function handleKeyDown(e) {
    if (e.key === "Enter") {
      askAI();
    }
  }

  return (
    <div className="bg-white rounded-2xl shadow-lg p-8">
      {/* Heading */}

      <div className="flex items-center gap-3 mb-6">
        <Bot className="text-blue-600" size={32} />

        <div>
          <h2 className="text-2xl font-bold text-gray-900">
            AI Business Assistant
          </h2>

          <p className="text-sm text-gray-500">
            Ask questions and explore governed business insights
          </p>
        </div>
      </div>

      {/* Question Input */}

      <div className="flex flex-col sm:flex-row gap-3">
        <input
          type="text"
          placeholder="Ask anything about your business..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={handleKeyDown}
          className="flex-1 border border-gray-300 rounded-xl p-4 text-gray-800 outline-none focus:ring-2 focus:ring-blue-500"
        />

        <button
          onClick={askAI}
          disabled={loading}
          className="bg-blue-600 text-white px-8 py-3 rounded-xl hover:bg-blue-700 transition disabled:opacity-60 disabled:cursor-not-allowed"
        >
          {loading ? "Thinking..." : "Ask AI"}
        </button>
      </div>

      {/* Loading */}

      {loading && (
        <div className="mt-6 bg-blue-50 rounded-xl p-5">
          <p className="text-blue-600 font-medium">
            MetricMind is analyzing your business data...
          </p>
        </div>
      )}

      {/* Normal AI Responses */}

      {answer && answer.intent !== "BUSINESS_ANALYSIS" && (
        <div className="mt-6 bg-slate-100 rounded-xl p-5">
          {answer.metric && (
            <h3 className="font-bold text-blue-600 text-xl mb-2">
              {answer.metric}
            </h3>
          )}

          <p className="text-gray-700">
            {answer.explanation || answer.message}
          </p>

          {answer.timestamp && (
            <p className="mt-3 text-sm text-gray-500">
              {new Date(answer.timestamp).toLocaleString()}
            </p>
          )}
        </div>
      )}

      {/* Business Performance Analysis */}

      {answer && answer.intent === "BUSINESS_ANALYSIS" && (
        <div className="mt-6 space-y-5">
          {/* Analysis Heading */}

          <div className="bg-blue-50 border border-blue-100 rounded-xl p-5">
            <div className="flex items-center gap-3">
              <BarChart3 className="text-blue-600" size={28} />

              <div>
                <h3 className="text-xl font-bold text-gray-900">
                  Business Performance Analysis
                </h3>

                <p className="text-sm text-gray-600">
                  Governed multi-step business drilldown
                </p>
              </div>
            </div>
          </div>

          {/* Overall KPIs */}

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="bg-green-50 border border-green-100 rounded-xl p-5">
              <p className="text-sm font-medium text-gray-500">
                Total Sales
              </p>

              <p className="mt-2 text-2xl font-bold text-green-700">
                $
                {answer.analysis?.overall_metrics?.total_sales?.toLocaleString(
                  "en-US",
                  {
                    minimumFractionDigits: 2,
                    maximumFractionDigits: 2,
                  }
                )}
              </p>
            </div>

            <div className="bg-purple-50 border border-purple-100 rounded-xl p-5">
              <p className="text-sm font-medium text-gray-500">
                Total Profit
              </p>

              <p className="mt-2 text-2xl font-bold text-purple-700">
                $
                {answer.analysis?.overall_metrics?.total_profit?.toLocaleString(
                  "en-US",
                  {
                    minimumFractionDigits: 2,
                    maximumFractionDigits: 2,
                  }
                )}
              </p>
            </div>
          </div>

          {/* Strongest Region and Category */}

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="bg-white border rounded-xl p-5">
              <div className="flex items-center gap-2 mb-3">
                <MapPin className="text-blue-600" size={22} />

                <h4 className="font-bold text-gray-900">
                  Strongest Region
                </h4>
              </div>

              <p className="text-xl font-bold text-blue-600">
                {answer.analysis?.top_region?.region}
              </p>

              <p className="mt-2 text-gray-600">
                Sales:{" "}
                <span className="font-semibold">
                  $
                  {answer.analysis?.top_region?.sales?.toLocaleString(
                    "en-US",
                    {
                      minimumFractionDigits: 2,
                      maximumFractionDigits: 2,
                    }
                  )}
                </span>
              </p>

              <p className="text-gray-600">
                Profit:{" "}
                <span className="font-semibold">
                  $
                  {answer.analysis?.top_region?.profit?.toLocaleString(
                    "en-US",
                    {
                      minimumFractionDigits: 2,
                      maximumFractionDigits: 2,
                    }
                  )}
                </span>
              </p>
            </div>

            <div className="bg-white border rounded-xl p-5">
              <div className="flex items-center gap-2 mb-3">
                <Package className="text-purple-600" size={22} />

                <h4 className="font-bold text-gray-900">
                  Strongest Category
                </h4>
              </div>

              <p className="text-xl font-bold text-purple-600">
                {answer.analysis?.top_category?.category}
              </p>

              <p className="mt-2 text-gray-600">
                Sales:{" "}
                <span className="font-semibold">
                  $
                  {answer.analysis?.top_category?.sales?.toLocaleString(
                    "en-US",
                    {
                      minimumFractionDigits: 2,
                      maximumFractionDigits: 2,
                    }
                  )}
                </span>
              </p>
            </div>
          </div>
          {/* Business Performance Chart */}

<div className="bg-white border rounded-xl p-5">

  <h4 className="font-bold text-gray-900 mb-5">
    Sales Performance Comparison
  </h4>

  <div className="space-y-5">

   {/* Strongest Region */}

<div>

  <div className="flex justify-between mb-2">

    <span className="font-medium text-gray-700">

      {answer.analysis?.top_region?.region} Region

    </span>

    <span className="font-semibold text-blue-600">

      $
      {answer.analysis?.top_region?.sales?.toLocaleString(
        "en-US",
        {
          minimumFractionDigits: 2,
          maximumFractionDigits: 2,
        }
      )}

    </span>

  </div>

  <div className="w-full bg-gray-200 rounded-full h-4 overflow-hidden">

    <div
      className="bg-blue-600 h-4 rounded-full"
      style={{
        width: `${
          (
            answer.analysis?.top_region?.sales /
            Math.max(
              answer.analysis?.top_region?.sales || 0,
              answer.analysis?.top_category?.sales || 0
            )
          ) * 100
        }%`,
      }}
    />

  </div>

</div>


{/* Strongest Category */}

<div>

  <div className="flex justify-between mb-2">

    <span className="font-medium text-gray-700">

      {answer.analysis?.top_category?.category} Category

    </span>

    <span className="font-semibold text-purple-600">

      $
      {answer.analysis?.top_category?.sales?.toLocaleString(
        "en-US",
        {
          minimumFractionDigits: 2,
          maximumFractionDigits: 2,
        }
      )}

    </span>

  </div>

  <div className="w-full bg-gray-200 rounded-full h-4 overflow-hidden">

    <div
      className="bg-purple-600 h-4 rounded-full"
      style={{
        width: `${
          (
            answer.analysis?.top_category?.sales /
            Math.max(
              answer.analysis?.top_region?.sales || 0,
              answer.analysis?.top_category?.sales || 0
            )
          ) * 100
        }%`,
      }}
    />

  </div>

</div>

  </div>

</div>
{/* Dynamic Performance Charts */}

{answer.analysis?.regional_performance && (

  <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">

    {/* Sales by Region */}

    <div className="bg-white border rounded-xl p-5">

      <h4 className="font-bold text-gray-900 text-lg mb-5">

        Sales by Region

      </h4>

      <div className="h-72">

        <ResponsiveContainer width="100%" height="100%">

          <BarChart
            data={answer.analysis.regional_performance}
          >

            <CartesianGrid strokeDasharray="3 3" />

            <XAxis dataKey="region" />

            <YAxis />

            <Tooltip
              formatter={(value) =>
                `$${Number(value).toLocaleString(
                  "en-US",
                  {
                    minimumFractionDigits: 2,
                    maximumFractionDigits: 2,
                  }
                )}`
              }
            />

            <Bar
              dataKey="sales"
              name="Sales"
              fill="#2563eb"
              radius={[6, 6, 0, 0]}
            />

          </BarChart>

        </ResponsiveContainer>

      </div>

    </div>


    {/* Sales by Category */}

    <div className="bg-white border rounded-xl p-5">

      <h4 className="font-bold text-gray-900 text-lg mb-5">

        Sales by Category

      </h4>

      <div className="h-72">

        <ResponsiveContainer width="100%" height="100%">

          <BarChart
            data={answer.analysis.category_performance}
          >

            <CartesianGrid strokeDasharray="3 3" />

            <XAxis dataKey="category" />

            <YAxis />

            <Tooltip
              formatter={(value) =>
                `$${Number(value).toLocaleString(
                  "en-US",
                  {
                    minimumFractionDigits: 2,
                    maximumFractionDigits: 2,
                  }
                )}`
              }
            />

            <Bar
              dataKey="sales"
              name="Sales"
              fill="#9333ea"
              radius={[6, 6, 0, 0]}
            />

          </BarChart>

        </ResponsiveContainer>

      </div>

    </div>

  </div>

)}

          {/* AI Summary */}

          <div className="bg-slate-100 rounded-xl p-5">
            <div className="flex items-center gap-2 mb-2">
              <TrendingUp className="text-blue-600" size={22} />

              <h4 className="font-bold text-gray-900">
                Business Insight
              </h4>
            </div>

            <p className="text-gray-700 leading-relaxed">
              {answer.analysis?.summary}
            </p>
          </div>

          {/* Analysis Steps */}

          {answer.analysis?.steps && (
            <div className="border rounded-xl p-5">
              <h4 className="font-bold text-gray-900 mb-4">
                Analysis Process
              </h4>

              <div className="space-y-3">
                {answer.analysis.steps.map((item) => (
                  <div
                    key={item.step}
                    className="flex items-start gap-3"
                  >
                    <span className="flex items-center justify-center min-w-7 h-7 bg-blue-600 text-white text-sm font-bold rounded-full">
                      {item.step}
                    </span>

                    <p className="text-gray-700 pt-1">
                      {item.action}
                    </p>
                  </div>
                ))}
              </div>
            </div>
          )}
          {/* View Analysis Process */}

{answer.analysis?.steps && (

  <div className="mt-6">

    <button
      onClick={() => setShowProcess(!showProcess)}
      className="border border-blue-600 text-blue-600 px-5 py-2 rounded-lg hover:bg-blue-50 transition"
    >

      {showProcess
        ? "Hide Analysis Process"
        : "View Analysis Process"}

    </button>


    {showProcess && (

      <div className="mt-4 bg-white border rounded-xl p-5">

        <h4 className="font-bold text-gray-900 mb-4">

          Governed Analysis Process

        </h4>


        <div className="space-y-4">

          {answer.analysis.steps.map((item) => (

            <div
              key={item.step}
              className="flex items-start gap-4"
            >

              <div className="flex-shrink-0 w-8 h-8 rounded-full bg-blue-600 text-white flex items-center justify-center font-bold">

                {item.step}

              </div>


              <p className="text-gray-700 pt-1">

                {item.action}

              </p>

            </div>

          ))}

        </div>

      </div>

    )}

  </div>

)}
{/* View API Call */}

{answer.api_call && (

  <details className="mt-6 bg-white border rounded-xl p-5">

    <summary className="cursor-pointer font-bold text-blue-600">

      View API Call

    </summary>

    <div className="mt-4 space-y-3 text-sm">

      <div>
        <strong>Endpoint:</strong> {answer.api_call.endpoint}
      </div>

      <div>
        <strong>Service:</strong> {answer.api_call.service}
      </div>

      <div>
        <strong>Query Type:</strong> {answer.api_call.query_type}
      </div>

      <div>
        <strong>Database:</strong> {answer.api_call.database}
      </div>

      <div>
        <strong>Semantic Layer:</strong> {answer.api_call.semantic_layer}
      </div>

      <div>
        <strong>SQL Generated:</strong>{" "}
        {answer.api_call.sql_generated ? "Yes" : "No"}
      </div>

      <div>
        <strong>Status:</strong> {answer.api_call.status}
      </div>

    </div>

  </details>

)}
{
showSemantic &&
answer?.analysis?.semantic_metrics && (

<div className="mt-5 bg-white border rounded-xl p-4">

<h3 className="font-bold text-green-700 mb-4">
Governed Semantic Metrics
</h3>

{
Object.entries(answer.analysis.semantic_metrics).map(
([key, metric]) => (

<div
key={key}
className="mb-5 border-b pb-3 last:border-b-0"
>

<p>
<b>Name:</b> {metric.name}
</p>

<p>
<b>Description:</b> {metric.description}
</p>

<p>
<b>Formula:</b>
</p>

<pre className="bg-gray-100 rounded p-2 mt-1 overflow-x-auto">
{metric.formula}
</pre>

<p className="mt-2">
<b>Business Definition:</b>
</p>

<p className="text-gray-700">
{metric.business_definition}
</p>

</div>

)
)
}

</div>

)
}
<button
    onClick={() => setShowSemantic(!showSemantic)}
    className="mt-3 ml-3 bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700 transition"
>
    {showSemantic
        ? "Hide Semantic Definitions"
        : "View Semantic Definitions"}
</button>

          {/* Timestamp */}

          {answer.timestamp && (
            <p className="text-sm text-gray-500">
              Analysis generated:{" "}
              {new Date(answer.timestamp).toLocaleString()}
            </p>
          )}
        </div>
      )}
    </div>
  );
}