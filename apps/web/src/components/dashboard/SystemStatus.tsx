"use client";

import { useEffect, useState } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { checkHealth, checkDatabaseHealth } from "@/lib/api";

export default function SystemStatus() {
  const [apiStatus, setApiStatus] = useState<"loading" | "healthy" | "unhealthy">("loading");
  const [dbStatus, setDbStatus] = useState<"loading" | "healthy" | "unhealthy">("loading");
  const [lastCheck, setLastCheck] = useState<string>("Never");

  useEffect(() => {
    const checkStatus = async () => {
      try {
        const health = await checkHealth();
        setApiStatus(health.status === "healthy" ? "healthy" : "unhealthy");
        setLastCheck(new Date(health.timestamp).toLocaleTimeString());
      } catch {
        setApiStatus("unhealthy");
      }

      try {
        const dbHealth = await checkDatabaseHealth();
        setDbStatus(dbHealth.connected ? "healthy" : "unhealthy");
      } catch {
        setDbStatus("unhealthy");
      }
    };

    checkStatus();
    const interval = setInterval(checkStatus, 30000);
    return () => clearInterval(interval);
  }, []);

  const getStatusColor = (status: string) => {
    switch (status) {
      case "healthy":
        return "text-green-600";
      case "unhealthy":
        return "text-red-600";
      default:
        return "text-gray-500";
    }
  };

  const getStatusText = (status: string) => {
    switch (status) {
      case "healthy":
        return "Connected";
      case "unhealthy":
        return "Disconnected";
      default:
        return "Checking...";
    }
  };

  return (
    <Card>
      <CardHeader>
        <CardTitle>System Status</CardTitle>
        <CardDescription>API and data ingestion health</CardDescription>
      </CardHeader>
      <CardContent>
        <div className="space-y-3">
          <div className="flex items-center justify-between">
            <span className="text-sm font-medium">API Server</span>
            <span className={`text-sm font-medium ${getStatusColor(apiStatus)}`}>
              {getStatusText(apiStatus)}
            </span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-sm font-medium">Database</span>
            <span className={`text-sm font-medium ${getStatusColor(dbStatus)}`}>
              {getStatusText(dbStatus)}
            </span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-sm font-medium">Last Check</span>
            <span className="text-sm text-muted-foreground">{lastCheck}</span>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}