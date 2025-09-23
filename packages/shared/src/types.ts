export interface Outlet {
  id: string;
  name: string;
  url: string;
  feedUrl?: string;
  sitemapUrl?: string;
  enabled: boolean;
}

export interface Article {
  id: string;
  outletId: string;
  title: string;
  url: string;
  publishedAt: Date;
  author?: string;
  summary?: string;
  topics: string[];
  content?: string;
}

export interface Metric {
  id: string;
  outletId: string;
  date: Date;
  articleCount: number;
  topicCounts: Record<string, number>;
}