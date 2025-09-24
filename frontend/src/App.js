import React, { useState } from "react";

function App() {
  const [text, setText] = useState("");
  const [imageFile, setImageFile] = useState(null);
  const [summary, setSummary] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!text.trim()) {
      setError("Please enter some text to summarize.");
      return;
    }

    setError("");
    setLoading(true);
    setSummary("");

    try {
      const formData = new FormData();
      formData.append("text", text);
      if (imageFile) {
        formData.append("image", imageFile);
      }

      const response = await fetch("http://127.0.0.1:8000/summarize", {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error(`Server error: ${response.statusText}`);
      }

      const data = await response.json();
      setSummary(data.summary);
    } catch (err) {
      setError("Failed to get summary. Try again.");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: 600, margin: "auto", padding: 20 }}>
      <h1>Multimodal News Summarization</h1>

      <form onSubmit={handleSubmit}>
        <label>
          Enter News Text:
          <textarea
            value={text}
            onChange={(e) => setText(e.target.value)}
            rows={6}
            style={{ width: "100%", marginTop: 5 }}
            placeholder="Paste news text here..."
          />
        </label>

        <label style={{ display: "block", marginTop: 20 }}>
          Upload Image (optional):
          <input
            type="file"
            accept="image/*"
            onChange={(e) => setImageFile(e.target.files[0])}
            style={{ display: "block", marginTop: 5 }}
          />
        </label>

        <button
          type="submit"
          disabled={loading}
          style={{ marginTop: 20, padding: "10px 20px" }}
        >
          {loading ? "Summarizing..." : "Summarize"}
        </button>
      </form>

      {error && (
        <div style={{ marginTop: 20, color: "red" }}>
          <strong>Error:</strong> {error}
        </div>
      )}

      {summary && (
        <div
          style={{
            marginTop: 30,
            padding: 15,
            backgroundColor: "#f0f0f0",
            borderRadius: 5,
          }}
        >
          <h3>Summary:</h3>
          <p>{summary}</p>
        </div>
      )}
    </div>
  );
}

export default App;
