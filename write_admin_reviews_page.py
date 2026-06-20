content = '''import { useSession } from "next-auth/react";
import { useRouter } from "next/router";
import { useState, useEffect } from "react";
import Layout from "../../components/layout/Layout";

function AdminReviewsContent() {
  const { data: session } = useSession();
  const router = useRouter();
  const [reviews, setReviews] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (session && session.user.role !== "admin") { router.push("/"); return; }
    if (session) fetchReviews();
  }, [session]);

  const fetchReviews = async () => {
    const res = await fetch("/api/admin/reviews");
    const data = await res.json();
    setReviews(data.reviews || []);
    setLoading(false);
  };

  const deleteReview = async (reviewId) => {
    if (!confirm("Delete this review?")) return;
    await fetch("/api/admin/reviews", {
      method: "DELETE",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ reviewId }),
    });
    setReviews(reviews.filter(r => r._id !== reviewId));
  };

  const s = {
    page: { paddingTop: "6rem", padding: "6rem 3rem 3rem", minHeight: "100vh" },
    title: { color: "#fff", fontSize: "2rem", fontWeight: "700", marginBottom: "1.5rem" },
    list: { display: "flex", flexDirection: "column", gap: "1rem" },
    card: { backgroundColor: "#1a1a1a", border: "1px solid #333", borderRadius: "12px", padding: "1.25rem" },
    header: { display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "0.5rem" },
    movieTitle: { color: "#fff", fontWeight: "600", fontSize: "1rem" },
    rating: { backgroundColor: "#f5c518", color: "#000", padding: "0.2rem 0.6rem", borderRadius: "6px", fontWeight: "700", fontSize: "0.85rem" },
    comment: { color: "#ccc", fontSize: "0.9rem", lineHeight: 1.5, marginBottom: "0.75rem" },
    meta: { display: "flex", justifyContent: "space-between", alignItems: "center" },
    user: { color: "#999", fontSize: "0.8rem" },
    deleteBtn: { backgroundColor: "transparent", border: "1px solid #e50914", color: "#e50914", padding: "0.35rem 0.85rem", borderRadius: "6px", cursor: "pointer", fontSize: "0.8rem" },
    empty: { color: "#666", textAlign: "center", padding: "3rem 0" },
  };

  if (loading) return <div style={{ color: "#ccc", paddingTop: "8rem", textAlign: "center" }}>Loading reviews...</div>;

  return (
    <div style={s.page}>
      <h1 style={s.title}>Moderate Reviews ({reviews.length})</h1>
      {reviews.length === 0 ? (
        <div style={s.empty}>No reviews yet.</div>
      ) : (
        <div style={s.list}>
          {reviews.map(review => (
            <div key={review._id} style={s.card}>
              <div style={s.header}>
                <span style={s.movieTitle}>{review.movieTitle}</span>
                <span style={s.rating}>{review.rating}/10</span>
              </div>
              <p style={s.comment}>{review.comment}</p>
              <div style={s.meta}>
                <span style={s.user}>by {review.userName}</span>
                <button style={s.deleteBtn} onClick={() => deleteReview(review._id)}>Delete</button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default function AdminReviews() {
  return (
    <Layout>
      <AdminReviewsContent />
    </Layout>
  );
}
'''

with open("pages/admin/reviews.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))