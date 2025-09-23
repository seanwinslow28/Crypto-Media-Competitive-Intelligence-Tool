from datetime import datetime, date, timedelta
from typing import Dict, List, Optional
from collections import defaultdict
import uuid
import logging

logger = logging.getLogger(__name__)


class MetricsEngine:
    """
    Calculate Share of Voice (SOV), frequency metrics, and trending topics.
    """

    def calculate_daily_metrics(self, articles: List[Dict], outlets: List[Dict]) -> List[Dict]:
        """
        Calculate daily metrics per outlet.
        """
        outlet_metrics = defaultdict(lambda: {
            "article_count": 0,
            "topic_counts": defaultdict(int),
            "article_lengths": [],
            "social_engagement": 0
        })

        for article in articles:
            outlet_id = article["outlet_id"]
            metrics = outlet_metrics[outlet_id]

            metrics["article_count"] += 1

            for topic in article.get("topics", []):
                metrics["topic_counts"][topic] += 1

            if article.get("summary"):
                metrics["article_lengths"].append(len(article["summary"]))

            if article.get("social_metrics"):
                for platform, count in article["social_metrics"].items():
                    metrics["social_engagement"] += count

        results = []
        for outlet in outlets:
            outlet_id = outlet["id"]
            if outlet_id not in outlet_metrics:
                continue

            metrics = outlet_metrics[outlet_id]
            avg_length = (
                sum(metrics["article_lengths"]) // len(metrics["article_lengths"])
                if metrics["article_lengths"] else 0
            )

            results.append({
                "id": str(uuid.uuid4()),
                "outlet_id": outlet_id,
                "date": date.today(),
                "article_count": metrics["article_count"],
                "topic_counts": dict(metrics["topic_counts"]),
                "avg_article_length": avg_length,
                "total_social_engagement": metrics["social_engagement"],
                "calculated_at": datetime.utcnow()
            })

        return results

    def calculate_share_of_voice(self, articles: List[Dict], topic: Optional[str] = None) -> Dict:
        """
        Calculate share of voice across outlets for a specific topic or all topics.
        """
        outlet_counts = defaultdict(int)
        total_count = 0

        for article in articles:
            if topic:
                if topic in article.get("topics", []):
                    outlet_counts[article["outlet_id"]] += 1
                    total_count += 1
            else:
                outlet_counts[article["outlet_id"]] += 1
                total_count += 1

        if total_count == 0:
            return {"total": 0, "outlets": {}}

        sov = {}
        for outlet_id, count in outlet_counts.items():
            sov[outlet_id] = {
                "count": count,
                "percentage": round((count / total_count) * 100, 2)
            }

        return {
            "topic": topic or "all",
            "total": total_count,
            "outlets": sov,
            "calculated_at": datetime.utcnow().isoformat()
        }

    def calculate_topic_metrics(self, articles: List[Dict], lookback_days: int = 7) -> List[Dict]:
        """
        Calculate metrics per topic including trending scores.
        """
        topic_data = defaultdict(lambda: {
            "total_articles": 0,
            "outlet_breakdown": defaultdict(int),
            "daily_counts": defaultdict(int),
            "authors": set()
        })

        cutoff_date = datetime.utcnow() - timedelta(days=lookback_days)

        for article in articles:
            article_date = article.get("published_at")
            if isinstance(article_date, str):
                article_date = datetime.fromisoformat(article_date)

            if article_date < cutoff_date:
                continue

            for topic in article.get("topics", []):
                data = topic_data[topic]
                data["total_articles"] += 1
                data["outlet_breakdown"][article["outlet_id"]] += 1
                day_key = article_date.date().isoformat()
                data["daily_counts"][day_key] += 1
                if article.get("author"):
                    data["authors"].add(article["author"])

        results = []
        for topic, data in topic_data.items():
            trending_score = self._calculate_trending_score(data["daily_counts"])

            sov_data = self.calculate_share_of_voice(articles, topic)

            results.append({
                "id": str(uuid.uuid4()),
                "topic": topic,
                "date": date.today(),
                "total_articles": data["total_articles"],
                "outlet_breakdown": dict(data["outlet_breakdown"]),
                "share_of_voice": sov_data["outlets"],
                "trending_score": trending_score,
                "unique_authors": len(data["authors"]),
                "calculated_at": datetime.utcnow()
            })

        results.sort(key=lambda x: x["trending_score"], reverse=True)
        return results

    def _calculate_trending_score(self, daily_counts: Dict[str, int]) -> float:
        """
        Calculate trending score based on recent activity and momentum.
        """
        if not daily_counts:
            return 0.0

        sorted_dates = sorted(daily_counts.keys())
        recent_counts = []
        weights = []

        for i, date_key in enumerate(sorted_dates[-7:]):
            recent_counts.append(daily_counts[date_key])
            weights.append(1 + (i * 0.2))

        if not recent_counts:
            return 0.0

        weighted_sum = sum(count * weight for count, weight in zip(recent_counts, weights))
        max_possible = sum(weights) * max(recent_counts) if recent_counts else 1

        momentum = 0.0
        if len(recent_counts) >= 3:
            recent_avg = sum(recent_counts[-3:]) / 3
            older_avg = sum(recent_counts[:-3]) / len(recent_counts[:-3]) if len(recent_counts) > 3 else recent_avg
            if older_avg > 0:
                momentum = (recent_avg - older_avg) / older_avg

        base_score = (weighted_sum / max_possible) * 100
        momentum_bonus = max(0, min(20, momentum * 20))

        return round(base_score + momentum_bonus, 2)

    def get_frequency_trends(self, daily_metrics: List[Dict], days: int = 30) -> Dict:
        """
        Calculate publication frequency trends over time.
        """
        cutoff_date = date.today() - timedelta(days=days)

        trends = defaultdict(lambda: {
            "dates": [],
            "counts": [],
            "total": 0,
            "daily_average": 0
        })

        for metric in daily_metrics:
            metric_date = metric["date"]
            if metric_date < cutoff_date:
                continue

            outlet_id = metric["outlet_id"]
            trends[outlet_id]["dates"].append(metric_date.isoformat())
            trends[outlet_id]["counts"].append(metric["article_count"])
            trends[outlet_id]["total"] += metric["article_count"]

        for outlet_id, data in trends.items():
            if data["counts"]:
                data["daily_average"] = round(data["total"] / len(data["counts"]), 2)

        return dict(trends)