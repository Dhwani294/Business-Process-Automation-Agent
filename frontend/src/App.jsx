
import { useState } from "react";
import axios from "axios";
import MermaidChart from "./components/MermaidChart";

export default function App() {
  const [prompt, setPrompt] = useState("");
  const [workflow, setWorkflow] = useState(null);
  const [chat, setChat] = useState("");

  const generateWorkflow = async () => {
    const res = await axios.post("http://localhost:8000/generate", {
      prompt
    });

    setWorkflow(res.data);
  };

  const refineWorkflow = async () => {
    const res = await axios.post("http://localhost:8000/refine", {
      workflow,
      message: chat
    });

    setWorkflow(res.data);
    setChat("");
  };

  return (
    <div className="container">
      <h1>⚡ Business Process Automation Agent</h1>

      <textarea
        placeholder="Describe your business process..."
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
      />

      <button onClick={generateWorkflow}>Generate Workflow</button>

      {workflow && (
        <>
          <div className="grid">
            <div className="card">
              <h2>Mermaid Flowchart</h2>
              <MermaidChart chart={workflow.mermaid} />
            </div>

            <div className="card">
              <h2>Workflow JSON</h2>
              <pre>{JSON.stringify(workflow, null, 2)}</pre>
            </div>
          </div>

          <div className="card">
            <h2>Summary</h2>
            <p>{workflow.summary}</p>
          </div>

          <div className="card">
            <h2>Refine Workflow</h2>
            <input
              value={chat}
              onChange={(e) => setChat(e.target.value)}
              placeholder="Add retry logic or approval conditions..."
            />
            <button onClick={refineWorkflow}>Apply Refinement</button>
          </div>
        </>
      )}
    </div>
  );
}
