content = '''import { useSession } from "next-auth/react";
import { useRouter } from "next/router";
import { useState, useEffect } from "react";
import Layout from "../components/layout/Layout";
import MovieCard from "../components/movie/MovieCard";

export default function WatchlistPage() {
  const { data: session, status } = useSession();
  const router = useRouter();
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (status === "unauthenticated") { router.push("/login"); return; }
    if (status === "authenticated") { fetchWatchlist(); }
  }, [status]);

  const fetchWatchlist = async () => {
    try {
      const res = await fetch("/api/watchlist");
      const data = await res.json();
      setItems(data.items || []);
    } catch (err) {
      setItems([]);
    }
    setLoading(false);
  };

  const removeItem = async (movieId) => {
    await fetch("/api/watchlist", {
      method: "DELETE",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ movieId }),
    });
    setItems(items.filter(item => item.movieId !== movieId));
  };

  const s = {
    page: { paddingTop: "6rem", minHeight: "100vh", padding: "6rem 3rem 3rem" },
    title: { color: "#fff", fontSize: "2rem", fontWeight: "700", marginBottom: "0.5rem" },
    subtitle: { color: "#999", marginBottom: "2rem" },
    grid: { display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(180px, 1fr))", gap: "1.5rem" },
    empty: { color: "#666", textAlign: "center", paddingTop: "4rem", fontSize: "1.1rem" },
    loading: { color: "#ccc", textAlign: "center", paddingTop: "4rem" },
    card: { position: "relative" },
    removeBtn: { position: "absolute", top: "8px", right: "8px", backgroundColor: "rgba(229,9,20,0.9)", color: "#fff", border: "none", borderRadius: "50%", width: "28px", height: "28px", cursor: "pointer", fontSize: "0.8rem", zIndex: 10, display: "flex", alignItems: "center", justifyContent: "center" },
  };

  if (loading) return <Layout><div style={s.loading}>Loading watchlist...</div></Layout>;

  return (
    <Layout>
      <div style={s.page}>
        <h1 style={s.title}>My Watchlist</h1>
        <p style={s.subtitle}>{items.length} movie{items.length !== 1 ? "s" : ""} saved</p>
        {items.length === 0 ? (
          <div style={s.empty}>
            <p>Your watchlist is empty.</p>
            <button onClick={() => router.push("/")} style={{ color: "#e50914", background: "none", border: "none", cursor: "pointer", fontSize: "1rem", marginTop: "1rem" }}>Browse Movies</button>
          </div>
        ) : (
          <div style={s.grid}>
            {items.map(item => (
              <div key={item.movieId} style={s.card}>
                <MovieCard movie={{ id: item.movieId, title: item.title, poster_path: item.posterPath, vote_average: item.voteAverage }} />
                <button style={s.removeBtn} onClick={() => removeItem(item.movieId)} title="Remove">✕</button>
              </div>
            ))}
          </div>
        )}
      </div>
    </Layout>
  );
}
'''

with open("pages/watchlist.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))