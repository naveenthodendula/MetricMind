"use client";

import { useState } from "react";
import axios from "axios";
import { Bot } from "lucide-react";

const API = "http://127.0.0.1:8000";

export default function AIAssistant() {

  const [question, setQuestion] = useState("");

  const [answer, setAnswer] = useState(null);

  const [loading, setLoading] = useState(false);

  async function askAI() {

    if (!question.trim()) return;

    setLoading(true);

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

  return (

    <div className="bg-white rounded-2xl shadow-lg p-8">

      <div className="flex items-center gap-3 mb-6">

        <Bot
          className="text-blue-600"
          size={32}
        />

        <h2 className="text-2xl font-bold">
          AI Business Assistant
        </h2>

      </div>

      <input
        type="text"
        placeholder="Ask anything about your business..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        className="w-full border rounded-xl p-4"
      />

      <button
        onClick={askAI}
        className="mt-4 bg-blue-600 text-white px-8 py-3 rounded-xl hover:bg-blue-700 transition"
      >
        Ask AI
      </button>

      {loading && (

        <p className="mt-6 text-blue-600">
          Thinking...
        </p>

      )}

      {answer && (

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

    </div>
  );
}