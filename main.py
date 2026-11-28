python
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional
import os

app = FastAPI(
    title="CloudPulse Telemetry & Alerting Engine",
    description="Enterprise Cloud Infrastructure Monitoring & Automated Incident Detection API",
    version="2.0.0"
)

API_SECRET_KEY = os.getenv("API_KEY", "tuwaiq-cloud-2026")

# قاعدة بيانات مؤقتة في الذاكرة مهيأة للعرض الفوري
telemetry_logs = [
    {"node": "gcp-riyadh-prod-01", "cpu": 42.5, "memory": 61.0, "status": "HEALTHY", "timestamp": "2026-11-28 06:30:00"},
    {"node": "gcp-riyadh-db-02", "cpu": 88.4, "memory": 79.2, "status": "CRITICAL_ALERT", "timestamp": "2026-11-28 06:40:00"},
]

class TelemetryPayload(BaseModel):
    node: str = Field(..., example="gcp-worker-node-03")
    cpu: float = Field(..., ge=0, le=100, example=65.4)
    memory: float = Field(..., ge=0, le=100, example=70.2)

@app.get("/health", tags=["System Health"])
def health_check():
    return {
        "status": "operational",
        "service": "CloudPulse Engine",
        "environment": os.getenv("RENDER_SERVICE_NAME", "cloud-production"),
        "timestamp": datetime.utcnow().isoformat()
    }

@app.post("/api/v1/telemetry", tags=["Telemetry Ingestion"])
def ingest_telemetry(payload: TelemetryPayload, x_api_key: Optional[str] = Header(None)):
    if x_api_key != API_SECRET_KEY:
        raise HTTPException(status_code=401, detail="Invalid or Missing API Key")
    
    status = "CRITICAL_ALERT" if (payload.cpu > 85.0 or payload.memory > 85.0) else "HEALTHY"
    record = {
        "node": payload.node,
        "cpu": payload.cpu,
        "memory": payload.memory,
        "status": status,
        "timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    }
    telemetry_logs.insert(0, record)
    return {"message": "Telemetry ingested successfully", "data": record}

@app.get("/api/v1/logs", tags=["Telemetry Ingestion"])
def get_logs():
    return {"total_nodes": len(telemetry_logs), "logs": telemetry_logs[:20]}

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def dashboard():
    rows = ""
    for log in telemetry_logs:
        badge_color = "#ef4444" if log["status"] == "CRITICAL_ALERT" else "#10b981"
        rows += f"""
        <tr style="border-bottom: 1px solid #1e293b;">
            <td style="padding: 14px; font-weight: bold; color: #38bdf8;">{log['node']}</td>
            <td style="padding: 14px;">{log['cpu']}%</td>
            <td style="padding: 14px;">{log['memory']}%</td>
            <td style="padding: 14px;"><span style="background:{badge_color}22; color:{badge_color}; padding:4px 10px; border-radius:6px; font-size:12px; font-weight:bold;">{log['status']}</span></td>
            <td style="padding: 14px; color: #94a3b8; font-size: 13px;">{log['timestamp']} UTC</td>
        </tr>
        """
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>CloudPulse | Cloud Infrastructure Telemetry</title>
        <style>
            body {{ background-color: #0b1120; color: #f8fafc; font-family: system-ui, -apple-system, sans-serif; margin: 0; padding: 30px; }}
            .container {{ max-width: 960px; margin: auto; }}
            .header {{ display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #1e293b; padding-bottom: 20px; margin-bottom: 30px; }}
            .card {{ background: #111827; border: 1px solid #1e293b; border-radius: 12px; padding: 20px; overflow-x: auto; }}
            .btn {{ background: #2563eb; color: white; text-decoration: none; padding: 10px 18px; border-radius: 8px; font-weight: 600; font-size: 14px; }}
            .btn:hover {{ background: #1d4ed8; }}
            table {{ width: 100%; border-collapse: collapse; text-align: left; }}
            th {{ color: #94a3b8; font-size: 13px; text-transform: uppercase; padding: 12px 14px; border-bottom: 1px solid #1e293b; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <div>
                    <h1 style="margin:0; font-size:24px;">CloudPulse Telemetry Engine</h1>
                    <p style="margin:5px 0 0; color:#94a3b8; font-size:14px;">Real-Time Cloud Node Monitoring & Automated Alerting</p>
                </div>
                <div>
                    <a href="/docs" class="btn">Interactive API Docs (Swagger)</a>
                </div>
            </div>
            <div class="card">
                <h3 style="margin-top:0; color:#e2e8f0;">Live Cluster Telemetry Stream</h3>
                <table>
                    <thead>
                        <tr>
                            <th>Cloud Node</th>
                            <th>CPU Load</th>
                            <th>Memory Usage</th>
                            <th>Health Status</th>
                            <th>Timestamp</th>
                        </tr>
                    </thead>
                    <tbody>{rows}</tbody>
                </table>
            </div>
        </div>
    </body>
    </html>
    """
