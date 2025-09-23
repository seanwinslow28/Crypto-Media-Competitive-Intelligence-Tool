import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import SystemStatus from "@/components/dashboard/SystemStatus";
import TrendingTopics from "@/components/dashboard/TrendingTopics";

export default function Dashboard() {
  return (
    <main className="container mx-auto p-6 space-y-6">
      <div className="space-y-2">
        <h1 className="text-3xl font-bold tracking-tight">Crypto Media Intelligence</h1>
        <p className="text-muted-foreground">
          Competitive analysis dashboard for crypto media outlets
        </p>
      </div>

      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
        <Card>
          <CardHeader>
            <CardTitle>Publication Frequency</CardTitle>
            <CardDescription>Articles published over time</CardDescription>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-muted-foreground">Chart coming soon...</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Share of Voice</CardTitle>
            <CardDescription>Topic coverage distribution</CardDescription>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-muted-foreground">Analysis coming soon...</p>
          </CardContent>
        </Card>

        <TrendingTopics />
      </div>

      <SystemStatus />
    </main>
  );
}