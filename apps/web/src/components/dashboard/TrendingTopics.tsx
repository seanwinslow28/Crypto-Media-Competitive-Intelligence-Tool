"use client";

import { useEffect, useState } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { getTrendingTopics, TrendingTopic } from "@/lib/api";

export default function TrendingTopics() {
  const [topics, setTopics] = useState<TrendingTopic[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchTopics = async () => {
      try {
        const data = await getTrendingTopics(5);
        setTopics(data.topics);
      } catch (error) {
        console.error("Failed to fetch trending topics:", error);
      } finally {
        setLoading(false);
      }
    };

    fetchTopics();
  }, []);

  return (
    <Card>
      <CardHeader>
        <CardTitle>Topic Leaderboard</CardTitle>
        <CardDescription>Trending topics this week</CardDescription>
      </CardHeader>
      <CardContent>
        {loading ? (
          <p className="text-sm text-muted-foreground">Loading topics...</p>
        ) : topics.length > 0 ? (
          <div className="space-y-3">
            {topics.map((topic, index) => (
              <div key={topic.topic} className="flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <span className="text-lg font-bold text-muted-foreground">
                    #{index + 1}
                  </span>
                  <div>
                    <p className="font-medium">{topic.topic}</p>
                    <p className="text-xs text-muted-foreground">
                      {topic.total_articles} articles
                    </p>
                  </div>
                </div>
                <div className="text-right">
                  <p className="text-sm font-medium">{topic.trending_score.toFixed(1)}</p>
                  <p className="text-xs text-muted-foreground">score</p>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-sm text-muted-foreground">No topics available yet. Run ingestion to populate data.</p>
        )}
      </CardContent>
    </Card>
  );
}