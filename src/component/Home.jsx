import { useState } from "react";

const initialData = {
  bedrooms: "",
  bathrooms: "",
  floors: "",
  waterfront: "",
  view: "",
  condition: "",
};

const fields = [
  { name: "bedrooms", label: "Total Bedrooms" },
  { name: "bathrooms", label: "Total Bathrooms" },
  { name: "floors", label: "Total floors" },
  { name: "waterfront", label: "Waterfront" },
  { name: "view", label: "House View"},
  { name: "condition", label: "House Condition"},
];

export default function Home() {
  const [data, setData] = useState(initialData);
  const [prediction, setPrediction] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setData({
      ...data,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setPrediction(null);

    if (Object.values(data).some((v) => v.trim() === "")) {
      setError("Please fill in all fields.");
      return;
    }

    const payload = Object.fromEntries(
      Object.entries(data).map(([key, value]) => [
        key,
        Number(value),
      ])
    );

    if (Object.values(payload).some((v) => !Number.isFinite(v))) {
      setError("Please enter valid numeric values.");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/predict",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(payload),
        }
      );

      if (!response.ok) {
        throw new Error("Prediction failed. Check your backend.");
      }

      const result = await response.json();

      const value =
        result.prediction ??
        result.predicted_price ??
        result.price;

      if (value === undefined || value === null) {
        throw new Error("The server returned no prediction.");
      }

      setPrediction(value);
    } catch (err) {
      setError(err.message || "Unable to connect to the server.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <div className="container">
        <header className="header">
          <h1> House Price Prediction</h1>
          <p>
            Enter the property details to estimate its
            market value.
          </p>
        </header>

        <form onSubmit={handleSubmit}>
          <div className="form-grid">
            {fields.map((field) => (
              <div className="form-group" key={field.name}>
                <label htmlFor={field.name}>
                  {field.label}
                </label>

                <input
                  id={field.name}
                  name={field.name}
                  type="number"
                  min={
                    field.name === "view" ||
                    field.name === "condition" ||
                    field.name === "waterfront"
                    ? 0
                    : 1
                   }
                  max={
                  field.name === "view"
                  ? 4
                  : field.name === "condition"
                  ? 5
                  : field.name === "waterfront"
                  ? 1
                  : undefined
                  }
                step="any"
                value={data[field.name]}
                onChange={handleChange}
                required
              />
              </div>
            ))}
          </div>
          {error && <p className="error">{error}</p>}

          <button type="submit" disabled={loading}>
            {loading ? "Predicting..." : "Predict House Price"}
          </button>
        </form>

        {prediction !== null && (
          <div className="result">
            <h2>Predicted House Value</h2>
            <p>
              {Number.isFinite(Number(prediction))
                ? `$${Number(prediction).toLocaleString("en-US", {
                    maximumFractionDigits: 2,
                  })}`
                : prediction}
            </p>
          </div>
        )}
      </div>
    </div>
  );
}