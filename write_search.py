content = '''import { useState, useEffect } from "react";
import { useRouter } from "next/router";
import Layout from "../components/layout/Layout";
import MovieCard from "../components/movie/MovieCard";

export default function Search() {
  const router = useRouter();
  const { q } = router.query;
  const [query, setQuery] = useState(q || "");
  const [movies, setMovies] = useState([]);
  const [loading, setLoading] = useState(false);
  const [searched, setSearched] = useState(false);

  useEffect(() => {
    if (q) { setQuery(q); doSearch(q); }
  }, [q]);

  const doSearch = async (searchQuery) => {
    if (!searchQuery.trim()) return;
    setLoading(true);
    setSearched(true);
    try {
      const res = await fetch("/api/movies/search?query=" + encodeURIComponent(searchQuery));
      const data = await res.json();
      setMovies(data.results || []);
    } catch (err) {
      setMovies([]);
    }
    setLoading(false);
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    router.push("/search?q=" + encodeURIComponent(query));
    doSearch(query);
  };

  const s = {
    page: { paddingTop: "6rem", minHeight: "100vh" },
    header: { padding: "0 3rem 2rem", maxWidth: "800px", margin: "0 auto" },
    title: { color: "#fff", fontSize: "2rem", fontWeight: "700", marginBottom: "1.5rem" },
    form: { display: "flex", gap: "1rem" },
    input: { flex: 1, padding: "0.9rem 1.25rem", backgroundColor: "#1a1a1a", border: "1px solid #444", borderRadius: "8px", color: "#fff", fontSize: "1.1rem", outline: "none" },
    btn: { backgroundColor: "#e50914", color: "#fff", border: "none", padding: "0.9rem 2rem", borderRadius: "8px", fontSize: "1rem", fontWeight: "600", cursor: "pointer" },
    results: { padding: "0 3rem", maxWidth: "1400px", margin: "0 auto" },
    resultsTitle: { color: "#ccc", fontSize: "1rem", marginBottom: "1.5rem" },
    grid: { display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(160px, 1fr))", gap: "1.25rem" },
    empty: { color: "#666", textAlign: "center", paddingTop: "4rem", fontSize: "1.1rem" },
    loading: { color: "#ccc", textAlign: "center", paddingTop: "4rem", fontSize: "1.1rem" },
  };

  return (
    <Layout>
      <div style={s.page}>
        <div style={s.header}>
          <h1 style={s.title}>Search Movies</h1>
          <form onSubmit={handleSubmit} style={s.form}>
            <input
              style={s.input}
              type="text"
              placeholder="Search for a movie..."
              value={query}
              onChange={e => setQuery(e.target.value)}
              autoFocus
            />
            <button type="submit" style={s.btn}>Search</button>
          </form>
        </div>
        <div style={s.results}>
          {loading && <div style={s.loading}>Searching...</div>}
          {!loading && searched && (
            <div style={s.resultsTitle}>
              {movies.length} result{movies.length !== 1 ? "s" : ""} for "{q}"
            </div>
          )}
          {!loading && movies.length > 0 && (
            <div style={s.grid}>
              {movies.map(movie => <MovieCard key={movie.id} movie={movie} />)}
            </div>
          )}
          {!loading && searched && movies.length === 0 && (
            <div style={s.empty}>No movies found for "{q}". Try a different search.</div>
          )}
          {!loading && !searched && (
            <div style={s.empty}>Type a movie title above and hit Search.</div>
          )}
        </div>
      </div>
    </Layout>
  );
}
'''

with open("pages/search.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))