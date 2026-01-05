import { useState } from "react";
import axios from "axios";

function App() {
  const [url, setUrl] = useState("");
  const [text, setText] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const analyze = async () => {
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const res = await axios.post("http://127.0.0.1:5000/analyze", {
        url,
        text,
      });

      setResult(res.data);
    } catch (err) {
      setError("Something went wrong. Try another article.");
    }

    setLoading(false);
  };

  return (
    <div style={{ width: "60%", margin: "auto", paddingTop: 40 }}>
      <h1>📰 News AI Analyzer</h1>

      <input
        style={{ width: "100%", padding: 10, marginTop: 10 }}
        placeholder="Enter News URL"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
      />

      <textarea
        style={{ width: "100%", padding: 10, marginTop: 10 }}
        rows="6"
        placeholder="Or paste article text here"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <button
        onClick={analyze}
        style={{ marginTop: 10, padding: "10px 20px", cursor: "pointer" }}
        disabled={loading}
      >
        {loading ? "Analyzing..." : "Analyze"}
      </button>

      {error && <p style={{ color: "red" }}>{error}</p>}

      {result && (
        <div style={{ marginTop: 20, padding: 15, border: "1px solid gray" }}>
          <h2>Summary</h2>
          <p>{result.summary}</p>

          <h3>Sentiment</h3>
          <p>
            {result.sentiment.label} ({result.sentiment.score})
          </p>

          <h3>Fake Probability</h3>
          <p>{result.fake_probability}</p>

          <h3>Bias</h3>
          <p>{result.bias}</p>

          <h3>Keywords</h3>
          <p>{result.keywords.join(", ")}</p>
        </div>
      )}
    </div>
  );
}

export default App;
