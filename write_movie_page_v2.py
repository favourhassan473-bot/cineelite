content = '''import { useState, useEffect } from "react";
import { useSession } from "next-auth/react";
import { useRouter } from "next/router";
import Layout from "../../components/layout/Layout";
import TrailerModal from "../../components/movie/TrailerModal";

export default function MovieDetail({ movie, error }) {
  const { data: session } = useSession();
  const router = useRouter();
  const [showTrailer, setShowTrailer] = useState(false);
  const [watchlistMsg, setWatchlistMsg] = useState("");
  const [reviewForm, setReviewForm] = useState({ rating: 8, comment: "" });
  const [reviewMsg, setReviewMsg] = useState("");
  const [reviews, setReviews] = useState([]);
  const [reviewsLoading, setReviewsLoading] = useState(true);

  useEffect(() => {
    if (movie) fetchReviews();
  }, [movie]);

  const fetchReviews = async () => {
    try {
      const res = await fetch("/api/reviews?movieId=" + movie.id);
      const data = await res.json();
      setReviews(data.reviews || []);
    } catch (err) {
      setReviews([]);
    }
    setReviewsLoading(false);
  };

  if (error || !movie) {
    return (
      <Layout>
        <div style={{ color: "#fff", textAlign: "center", paddingTop: "8rem" }}>
          <h1>Movie not found</h1>
          <button onClick={() => router.push("/")} style={{ color: "#e50914", background: "none", border: "none", cursor: "pointer", fontSize: "1rem", marginTop: "1rem" }}>Back to Home</button>
        </div>
      </Layout>
    );
  }

  const trailer = movie.videos && movie.videos.results && movie.videos.results.find(v => v.type === "Trailer" && v.site === "YouTube");
  const backdropUrl = movie.backdrop_path ? "https://image.tmdb.org/t/p/original" + movie.backdrop_path : null;
  const posterUrl = movie.poster_path ? "https://image.tmdb.org/t/p/w500" + movie.poster_path : "https://via.placeholder.com/300x450?text=No+Image";
  const cast = movie.credits && movie.credits.cast ? movie.credits.cast.slice(0, 8) : [];
  const genres = movie.genres || [];
  const runtime = movie.runtime ? Math.floor(movie.runtime / 60) + "h " + (movie.runtime % 60) + "m" : "N/A";

  const handleWatchlist = async () => {
    if (!session) { router.push("/login"); return; }
    const res = await fetch("/api/watchlist", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ movieId: movie.id, title: movie.title, posterPath: movie.poster_path, overview: movie.overview, releaseDate: movie.release_date, voteAverage: movie.vote_average }),
    });
    const data = await res.json();
    setWatchlistMsg(data.message);
    setTimeout(() => setWatchlistMsg(""), 3000);
  };

  const handleReview = async (e) => {
    e.preventDefault();
    if (!session) { router.push("/login"); return; }
    const res = await fetch("/api/reviews", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ movieId: movie.id, movieTitle: movie.title, rating: reviewForm.rating, comment: reviewForm.comment }),
    });
    const data = await res.json();
    setReviewMsg(data.message);
    if (res.ok) {
      setReviewForm({ rating: 8, comment: "" });
      fetchReviews();
    }
    setTimeout(() => setReviewMsg(""), 3000);
  };

  const formatDate = (dateStr) => {
    const d = new Date(dateStr);
    return d.toLocaleDateString("en-US", { year: "numeric", month: "short", day: "numeric" });
  };

  const s = {
    hero: { position: "relative", height: "60vh", backgroundImage: backdropUrl ? "url(" + backdropUrl + ")" : "none", backgroundSize: "cover", backgroundPosition: "center", backgroundColor: "#1a1a1a" },
    heroOverlay: { position: "absolute", inset: 0, background: "linear-gradient(to top, #0a0a0a 20%, rgba(0,0,0,0.4) 100%)" },
    content: { padding: "2rem 3rem", maxWidth: "1200px", margin: "0 auto" },
    topSection: { display: "flex", gap: "2.5rem", marginTop: "-8rem", position: "relative", zIndex: 10, flexWrap: "wrap" },
    poster: { width: "220px", height: "330px", objectFit: "cover", borderRadius: "12px", flexShrink: 0, border: "3px solid #333" },
    info: { flex: 1, minWidth: "280px", paddingTop: "8rem" },
    title: { color: "#fff", fontSize: "2.5rem", fontWeight: "700", marginBottom: "0.5rem" },
    meta: { color: "#999", fontSize: "0.95rem", marginBottom: "1rem", display: "flex", gap: "1rem", flexWrap: "wrap" },
    genres: { display: "flex", gap: "0.5rem", flexWrap: "wrap", marginBottom: "1rem" },
    genre: { backgroundColor: "#222", color: "#ccc", padding: "0.25rem 0.75rem", borderRadius: "20px", fontSize: "0.8rem", border: "1px solid #444" },
    overview: { color: "#ccc", lineHeight: 1.7, marginBottom: "1.5rem", fontSize: "1rem" },
    buttons: { display: "flex", gap: "1rem", flexWrap: "wrap" },
    playBtn: { backgroundColor: "#e50914", color: "#fff", border: "none", padding: "0.75rem 1.75rem", borderRadius: "8px", fontSize: "1rem", fontWeight: "600", cursor: "pointer" },
    watchBtn: { backgroundColor: "#333", color: "#fff", border: "1px solid #555", padding: "0.75rem 1.75rem", borderRadius: "8px", fontSize: "1rem", cursor: "pointer" },
    ratingScore: { backgroundColor: "#f5c518", color: "#000", padding: "0.3rem 0.75rem", borderRadius: "6px", fontWeight: "700", fontSize: "1.1rem", display: "inline-block", marginBottom: "1rem" },
    section: { marginTop: "3rem" },
    sectionTitle: { color: "#fff", fontSize: "1.3rem", fontWeight: "700", marginBottom: "1.25rem", borderLeft: "4px solid #e50914", paddingLeft: "0.75rem" },
    castGrid: { display: "flex", gap: "1rem", overflowX: "auto", paddingBottom: "0.5rem" },
    castCard: { flexShrink: 0, width: "110px", textAlign: "center" },
    castImg: { width: "80px", height: "80px", borderRadius: "50%", objectFit: "cover", backgroundColor: "#222", marginBottom: "0.5rem" },
    castName: { color: "#ccc", fontSize: "0.8rem", lineHeight: 1.3 },
    castChar: { color: "#666", fontSize: "0.75rem", marginTop: "0.2rem" },
    reviewBox: { backgroundColor: "#1a1a1a", padding: "1.5rem", borderRadius: "12px", border: "1px solid #333", marginBottom: "2rem" },
    input: { width: "100%", padding: "0.75rem", backgroundColor: "#2a2a2a", border: "1px solid #444", borderRadius: "8px", color: "#fff", fontSize: "1rem", marginBottom: "1rem", boxSizing: "border-box", resize: "vertical" },
    submitBtn: { backgroundColor: "#e50914", color: "#fff", border: "none", padding: "0.75rem 2rem", borderRadius: "8px", cursor: "pointer", fontWeight: "600", fontSize: "1rem" },
    msg: { color: "#4caf50", marginTop: "0.75rem", fontSize: "0.9rem" },
    backBtn: { color: "#ccc", background: "none", border: "none", cursor: "pointer", fontSize: "0.95rem", marginBottom: "1rem", padding: 0 },
    reviewList: { display: "flex", flexDirection: "column", gap: "1rem" },
    reviewCard: { backgroundColor: "#161616", border: "1px solid #2a2a2a", borderRadius: "10px", padding: "1.25rem" },
    reviewHeader: { display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "0.6rem" },
    reviewUser: { display: "flex", alignItems: "center", gap: "0.6rem" },
    avatar: { width: "32px", height: "32px", borderRadius: "50%", backgroundColor: "#e50914", display: "flex", alignItems: "center", justifyContent: "center", color: "#fff", fontWeight: "700", fontSize: "0.85rem" },
    userName: { color: "#fff", fontWeight: "600", fontSize: "0.9rem" },
    reviewDate: { color: "#666", fontSize: "0.75rem" },
    reviewRating: { backgroundColor: "#f5c51820", color: "#f5c518", padding: "0.2rem 0.6rem", borderRadius: "6px", fontWeight: "700", fontSize: "0.85rem" },
    reviewComment: { color: "#ccc", fontSize: "0.9rem", lineHeight: 1.6 },
    emptyReviews: { color: "#666", fontSize: "0.9rem", textAlign: "center", padding: "2rem 0" },
  };

  return (
    <Layout>
      {showTrailer && trailer && (
        <TrailerModal videoKey={trailer.key} onClose={() => setShowTrailer(false)} />
      )}

      <div style={s.hero}>
        <div style={s.heroOverlay} />
      </div>

      <div style={s.content}>
        <button style={s.backBtn} onClick={() => router.back()}>Back</button>

        <div style={s.topSection}>
          <img src={posterUrl} alt={movie.title} style={s.poster} />
          <div style={s.info}>
            <h1 style={s.title}>{movie.title}</h1>
            <div style={s.ratingScore}>Star {movie.vote_average ? movie.vote_average.toFixed(1) : "N/A"}</div>
            <div style={s.meta}>
              <span>Date: {movie.release_date ? movie.release_date.split("-")[0] : "N/A"}</span>
              <span>Time: {runtime}</span>
              <span>Lang: {movie.original_language ? movie.original_language.toUpperCase() : "N/A"}</span>
            </div>
            <div style={s.genres}>
              {genres.map(g => <span key={g.id} style={s.genre}>{g.name}</span>)}
            </div>
            <p style={s.overview}>{movie.overview}</p>
            <div style={s.buttons}>
              {trailer ? (
                <button style={s.playBtn} onClick={() => setShowTrailer(true)}>Watch Trailer</button>
              ) : (
                <button style={{ ...s.playBtn, backgroundColor: "#555", cursor: "not-allowed" }}>No Trailer Available</button>
              )}
              <button style={s.watchBtn} onClick={handleWatchlist}>+ Watchlist</button>
            </div>
            {watchlistMsg && <div style={s.msg}>{watchlistMsg}</div>}
          </div>
        </div>

        {cast.length > 0 && (
          <div style={s.section}>
            <h2 style={s.sectionTitle}>Cast</h2>
            <div style={s.castGrid}>
              {cast.map(member => (
                <div key={member.id} style={s.castCard}>
                  <img
                    src={member.profile_path ? "https://image.tmdb.org/t/p/w185" + member.profile_path : "https://via.placeholder.com/80x80?text=?"}
                    alt={member.name}
                    style={s.castImg}
                  />
                  <div style={s.castName}>{member.name}</div>
                  <div style={s.castChar}>{member.character}</div>
                </div>
              ))}
            </div>
          </div>
        )}

        <div style={s.section}>
          <h2 style={s.sectionTitle}>Reviews ({reviews.length})</h2>

          <div style={s.reviewBox}>
            {!session ? (
              <p style={{ color: "#999", margin: 0 }}>
                <button onClick={() => router.push("/login")} style={{ color: "#e50914", background: "none", border: "none", cursor: "pointer", fontSize: "1rem" }}>Sign in</button> to leave a review.
              </p>
            ) : (
              <form onSubmit={handleReview}>
                <label style={{ color: "#ccc", display: "block", marginBottom: "0.5rem" }}>Rating (1-10)</label>
                <input
                  type="number"
                  min="1"
                  max="10"
                  value={reviewForm.rating}
                  onChange={(e) => setReviewForm({ ...reviewForm, rating: e.target.value })}
                  style={{ ...s.input, width: "80px" }}
                />
                <label style={{ color: "#ccc", display: "block", marginBottom: "0.5rem" }}>Your Review</label>
                <textarea
                  rows={4}
                  placeholder="Write your thoughts about this movie..."
                  value={reviewForm.comment}
                  onChange={(e) => setReviewForm({ ...reviewForm, comment: e.target.value })}
                  style={s.input}
                  required
                />
                <button type="submit" style={s.submitBtn}>Submit Review</button>
                {reviewMsg && <div style={s.msg}>{reviewMsg}</div>}
              </form>
            )}
          </div>

          {reviewsLoading ? (
            <div style={s.emptyReviews}>Loading reviews...</div>
          ) : reviews.length === 0 ? (
            <div style={s.emptyReviews}>No reviews yet. Be the first to review this movie!</div>
          ) : (
            <div style={s.reviewList}>
              {reviews.map(review => (
                <div key={review._id} style={s.reviewCard}>
                  <div style={s.reviewHeader}>
                    <div style={s.reviewUser}>
                      <div style={s.avatar}>{review.userName.charAt(0).toUpperCase()}</div>
                      <div>
                        <div style={s.userName}>{review.userName}</div>
                        <div style={s.reviewDate}>{formatDate(review.createdAt)}</div>
                      </div>
                    </div>
                    <div style={s.reviewRating}>{review.rating}/10</div>
                  </div>
                  <p style={s.reviewComment}>{review.comment}</p>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </Layout>
  );
}

export async function getServerSideProps({ params }) {
  try {
    const res = await fetch("http://localhost:3000/api/movies/" + params.id);
    const movie = await res.json();
    if (!res.ok) return { props: { error: true } };
    return { props: { movie } };
  } catch (err) {
    return { props: { error: true } };
  }
}
'''

with open("pages/movies/[id].js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))