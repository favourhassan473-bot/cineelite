content = '''import { useState, useEffect } from "react";
import Layout from "../components/layout/Layout";
import MovieCard from "../components/movie/MovieCard";
import GenreFilter from "../components/ui/GenreFilter";

export default function Browse() {
  const [genres, setGenres] = useState([]);
  const [selectedGenre, setSelectedGenre] = useState(null);
  const [movies, setMovies] = useState([]);
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchGenres();
  }, []);

  useEffect(() => {
    fetchMovies();
  }, [selectedGenre, page]);

  const fetchGenres = async () => {
    try {
      const res = await fetch("/api/movies/genres");
      const data = await res.json();
      setGenres(data.genres || []);
    } catch (err) {
      setGenres([]);
    }
  };

  const fetchMovies = async () => {
    setLoading(true);
    try {
      let url = "/api/movies/browse?page=" + page;
      if (selectedGenre) url += "&genreId=" + selectedGenre;
      const res = await fetch(url);
      const data = await res.json();
      setMovies(data.results || []);
      setTotalPages(Math.min(data.total_pages || 1, 500));
    } catch (err) {
      setMovies([]);
    }
    setLoading(false);
  };

  const handleGenreSelect = (genreId) => {
    setSelectedGenre(genreId);
    setPage(1);
  };

  const s = {
    page: { paddingTop: "6rem", padding: "6rem 3rem 3rem", minHeight: "100vh" },
    title: { color: "#fff", fontSize: "2rem", fontWeight: "700", marginBottom: "1.5rem" },
    grid: { display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(180px, 1fr))", gap: "1.5rem", marginBottom: "2rem" },
    loading: { color: "#ccc", textAlign: "center", padding: "4rem 0" },
    pagination: { display: "flex", justifyContent: "center", alignItems: "center", gap: "1rem", marginTop: "2rem" },
    pageBtn: { backgroundColor: "#1a1a1a", color: "#fff", border: "1px solid #444", padding: "0.5rem 1.25rem", borderRadius: "8px", cursor: "pointer", fontSize: "0.95rem" },
    pageBtnDisabled: { opacity: 0.4, cursor: "not-allowed" },
    pageInfo: { color: "#999", fontSize: "0.9rem" },
  };

  return (
    <Layout>
      <div style={s.page}>
        <h1 style={s.title}>Browse Movies</h1>
        <GenreFilter genres={genres} selectedGenre={selectedGenre} onSelect={handleGenreSelect} />

        {loading ? (
          <div style={s.loading}>Loading movies...</div>
        ) : (
          <>
            <div style={s.grid}>
              {movies.map(movie => <MovieCard key={movie.id} movie={movie} />)}
            </div>
            <div style={s.pagination}>
              <button
                style={{ ...s.pageBtn, ...(page === 1 ? s.pageBtnDisabled : {}) }}
                onClick={() => page > 1 && setPage(page - 1)}
                disabled={page === 1}
              >
                Previous
              </button>
              <span style={s.pageInfo}>Page {page} of {totalPages}</span>
              <button
                style={{ ...s.pageBtn, ...(page === totalPages ? s.pageBtnDisabled : {}) }}
                onClick={() => page < totalPages && setPage(page + 1)}
                disabled={page === totalPages}
              >
                Next
              </button>
            </div>
          </>
        )}
      </div>
    </Layout>
  );
}
'''

with open("pages/browse.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))