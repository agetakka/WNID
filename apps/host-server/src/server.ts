import { createServer } from "node:http";
import { fileURLToPath } from "node:url";
import express from "express";
import { Server } from "socket.io";

const app = express();
const httpServer = createServer(app);
const io = new Server(httpServer);
const clientBuildPath = fileURLToPath(new URL("../../client/dist", import.meta.url));

app.get("/api/health", (_request, response) => {
  response.json({ status: "ok", service: "wnid-host", realtime: "ready" });
});

// Host menyajikan build lokal klien agar penggunaan LAN tidak bergantung pada CDN.
app.use(express.static(clientBuildPath));

io.on("connection", (socket) => {
  socket.emit("server:ready", { status: "connected" });
});

const port = Number(process.env.PORT ?? 3000);
httpServer.listen(port, "0.0.0.0", () => {
  console.log(`WNID host tersedia pada http://localhost:${port}`);
});
