import React, { useState } from "react";

const Settings = () => {
  const [apiKey, setApiKey] = useState("");
  const [model, setModel] = useState("mistral");

  const handleSave = () => {
    console.log("Saved settings:", { apiKey, model });
  };

  return (
    <div className="p-6 space-y-6 max-w-xl">
      <h1 className="text-2xl font-bold">Settings</h1>

      <div>
        <label className="block mb-2 font-semibold">LLM API Key</label>
        <input
          type="password"
          value={apiKey}
          onChange={(e) => setApiKey(e.target.value)}
          className="w-full border px-3 py-2 rounded"
        />
      </div>

      <div>
        <label className="block mb-2 font-semibold">Model</label>
        <select
          value={model}
          onChange={(e) => setModel(e.target.value)}
          className="w-full border px-3 py-2 rounded"
        >
          <option value="mistral">Mistral</option>
          <option value="llama">LLaMA</option>
          <option value="gpt">GPT</option>
        </select>
      </div>

      <button
        onClick={handleSave}
        className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
      >
        Save Settings
      </button>
    </div>
  );
};

export default Settings;