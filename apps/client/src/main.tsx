import React from "react";
import { createRoot } from "react-dom/client";
import { create } from "zustand";
import "./style.css";

type HostHealth = "checking" | "ready" | "offline";
const useAppStore = create<{ hostHealth: HostHealth; setHostHealth: (value: HostHealth) => void }>((set) => ({
  hostHealth: "checking",
  setHostHealth: (hostHealth) => set({ hostHealth }),
}));

function App() {
  const hostHealth = useAppStore((state) => state.hostHealth);
  const setHostHealth = useAppStore((state) => state.setHostHealth);

  React.useEffect(() => {
    fetch("/api/health")
      .then((response) => {
        if (!response.ok) throw new Error("Host tidak tersedia");
        return response.json() as Promise<{ status: string }>;
      })
      .then((health) => setHostHealth(health.status === "ok" ? "ready" : "offline"))
      .catch(() => setHostHealth("offline"));
  }, [setHostHealth]);

  return (
    <main className="shell">
      <div className="brand-mark" aria-hidden="true">WN</div>
      <p className="eyebrow">WNI Simulator Digital</p>
      <h1>Fondasi permainan sedang disiapkan.</h1>
      <p className="intro">Kerangka aplikasi lokal sudah aktif. Fitur permainan akan dibangun bertahap mengikuti baseline yang disetujui.</p>
      <div className={`status status--${hostHealth}`} role="status">
        <span className="status-dot" />
        {hostHealth === "ready" ? "Host lokal tersambung" : hostHealth === "offline" ? "Jalankan host server untuk pemeriksaan koneksi" : "Memeriksa host lokal…"}
      </div>
      <footer>Prototype WNID · UI ini belum menjalankan permainan</footer>
    </main>
  );
}

createRoot(document.getElementById("root")!).render(<React.StrictMode><App /></React.StrictMode>);
