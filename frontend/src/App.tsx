import { useEffect, useState } from "react";
import { healthApiV0HealthGet } from "@/client";

export function HealthStatus() {
  const [status, setStatus] = useState("Loading…");

  useEffect(() => {
    const controller = new AbortController();

    async function checkHealth() {
      try {
        const health = await healthApiV0HealthGet({
          throwOnError: true,
          signal: controller.signal,
        });

        if (!controller.signal.aborted) {
          setStatus(health.status);
        }
      } catch {
        if (!controller.signal.aborted) {
          setStatus("Unable to reach the API");
        }
      }
    }

    void checkHealth();

    return () => controller.abort();
  }, []);

  return <p>API health: {status}</p>;
}

function App() {
  return (
    <>
      <h1>Full Stack Template</h1>
      <HealthStatus />
    </>
  );
}

export default App;
