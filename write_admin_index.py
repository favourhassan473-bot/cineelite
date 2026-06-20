content = '''import { useSession } from "next-auth/react";
import { useRouter } from "next/router";
import { useState, useEffect } from "react";
import Layout from "../../components/layout/Layout";

function AdminDashboardContent() {
  const { data: session } = useSession();
  const router = useRouter();
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (session && session.user.role !== "admin") {
      router.push("/");
      return;
    }
    if (session) fetchStats();
  }, [session]);

  const fetchStats = async () => {
    try {
      const res = await fetch("/api/admin/stats");
      const data = await res.json();
      setStats(data);
    } catch (err) {
      setStats(null);
    }
    setLoading(false);
  };

  const s = {
    page: { paddingTop: "6rem", padding: "6rem 3rem 3rem", minHeight: "100vh" },
    title: { color: "#fff", fontSize: "2rem", fontWeight: "700", marginBottom: "0.5rem" },
    subtitle: { color: "#999", marginBottom: "2rem" },
    statsGrid: { display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: "1.25rem", marginBottom: "3rem" },
    statCard: { backgroundColor: "#1a1a1a", border: "1px solid #333", borderRadius: "12px", padding: "1.5rem" },
    statValue: { color: "#e50914", fontSize: "2.5rem", fontWeight: "700" },
    statLabel: { color: "#999", fontSize: "0.9rem", marginTop: "0.5rem" },
    navGrid: { display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))", gap: "1.25rem" },
    navCard: { backgroundColor: "#1a1a1a", border: "1px solid #333", borderRadius: "12px", padding: "1.5rem", cursor: "pointer", transition: "border-color 0.2s ease" },
    navTitle: { color: "#fff", fontSize: "1.1rem", fontWeight: "600", marginBottom: "0.5rem" },
    navDesc: { color: "#999", fontSize: "0.85rem" },
  };

  if (loading) return <div style={{ color: "#ccc", paddingTop: "8rem", textAlign: "center" }}>Loading dashboard...</div>;

  return (
    <div style={s.page}>
      <h1 style={s.title}>Admin Dashboard</h1>
      <p style={s.subtitle}>Welcome back, {session && session.user.name}</p>

      {stats && (
        <div style={s.statsGrid}>
          <div style={s.statCard}>
            <div style={s.statValue}>{stats.userCount}</div>
            <div style={s.statLabel}>Total Users</div>
          </div>
          <div style={s.statCard}>
            <div style={s.statValue}>{stats.reviewCount}</div>
            <div style={s.statLabel}>Total Reviews</div>
          </div>
          <div style={s.statCard}>
            <div style={s.statValue}>{stats.watchlistCount}</div>
            <div style={s.statLabel}>Watchlist Items</div>
          </div>
          <div style={s.statCard}>
            <div style={s.statValue}>{stats.adminCount}</div>
            <div style={s.statLabel}>Admins</div>
          </div>
        </div>
      )}

      <div style={s.navGrid}>
        <div style={s.navCard} onClick={() => router.push("/admin/users")}>
          <div style={s.navTitle}>Manage Users</div>
          <div style={s.navDesc}>View, promote, or remove user accounts</div>
        </div>
        <div style={s.navCard} onClick={() => router.push("/admin/reviews")}>
          <div style={s.navTitle}>Moderate Reviews</div>
          <div style={s.navDesc}>View and delete user reviews</div>
        </div>
      </div>
    </div>
  );
}

export default function AdminDashboard() {
  return (
    <Layout>
      <AdminDashboardContent />
    </Layout>
  );
}
'''

with open("pages/admin/index.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))