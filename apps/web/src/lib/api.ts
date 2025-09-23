const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export interface HealthCheck {
  status: string;
  timestamp: string;
  service: string;
  connected?: boolean;
}

export interface FrequencyData {
  outlet: string;
  period: string;
  data: Record<string, {
    dates: string[];
    counts: number[];
    total: number;
    daily_average: number;
  }>;
}

export interface ShareOfVoice {
  topic: string;
  period: string;
  data: {
    topic: string;
    total: number;
    outlets: Record<string, {
      count: number;
      percentage: number;
    }>;
    calculated_at: string;
  };
}

export interface TrendingTopic {
  topic: string;
  trending_score: number;
  total_articles: number;
  share_of_voice: Record<string, any>;
}

export interface TrendingTopics {
  limit: number;
  period: string;
  topics: TrendingTopic[];
}

export async function checkHealth(): Promise<HealthCheck> {
  const response = await fetch(`${API_URL}/health`);
  if (!response.ok) throw new Error("Health check failed");
  return response.json();
}

export async function checkDatabaseHealth(): Promise<HealthCheck> {
  const response = await fetch(`${API_URL}/health/db`);
  if (!response.ok) throw new Error("Database health check failed");
  return response.json();
}

export async function getPublicationFrequency(days: number = 7): Promise<FrequencyData> {
  const response = await fetch(`${API_URL}/api/metrics/frequency?days=${days}`);
  if (!response.ok) throw new Error("Failed to fetch frequency data");
  return response.json();
}

export async function getShareOfVoice(topic?: string, days: number = 7): Promise<ShareOfVoice> {
  const params = new URLSearchParams({ days: days.toString() });
  if (topic) params.append("topic", topic);

  const response = await fetch(`${API_URL}/api/metrics/share-of-voice?${params}`);
  if (!response.ok) throw new Error("Failed to fetch share of voice");
  return response.json();
}

export async function getTrendingTopics(limit: number = 10): Promise<TrendingTopics> {
  const response = await fetch(`${API_URL}/api/metrics/topics/trending?limit=${limit}`);
  if (!response.ok) throw new Error("Failed to fetch trending topics");
  return response.json();
}

export async function triggerIngestion(outletIds?: string[]): Promise<any> {
  const response = await fetch(`${API_URL}/api/ingestion/feeds`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ outlet_ids: outletIds }),
  });
  if (!response.ok) throw new Error("Failed to trigger ingestion");
  return response.json();
}