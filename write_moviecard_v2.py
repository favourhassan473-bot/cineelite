content = '''import { useRouter } from "next/router";
import { motion } from "framer-motion";
import { tmdb } from "../../lib/tmdb";

export default function MovieCard({ movie }) {
  const router = useRouter();

  const s = {
    card: { position: "relative", cursor: "pointer", borderRadius: "8px", overflow: "hidden", flexShrink: 0, width: "100%" },
    image: { width: "100%", aspectRatio: "2/3", objectFit: "cover", display: "block", backgroundColor: "#1a1a1a" },
    overlay: { position: "absolute", bottom: 0, left: 0, right: 0, background: "linear-gradient(transparent, rgba(0,0,0,0.95))", padding: "1rem 0.75rem 0.75rem" },
    title: { color: "#fff", fontSize: "0.85rem", fontWeight: "600", marginBottom: "0.25rem", whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" },
    rating: { color: "#f5c518", fontSize: "0.8rem" },
  };

  return (
    <motion.div
      style={s.card}
      onClick={() => router.push("/movies/" + movie.id)}
      initial={{ opacity: 0, y: 15 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      whileHover={{ scale: 1.06, transition: { duration: 0.25 } }}
      whileTap={{ scale: 0.97 }}
    >
      <img
        src={tmdb.imageUrl(movie.poster_path)}
        alt={movie.title}
        style={s.image}
        onError={(e) => { e.target.src = "https://via.placeholder.com/180x270?text=No+Image"; }}
      />
      <motion.div
        style={s.overlay}
        initial={{ opacity: 0 }}
        whileHover={{ opacity: 1 }}
      >
        <div style={s.title}>{movie.title}</div>
        <div style={s.rating}>Star {movie.vote_average ? movie.vote_average.toFixed(1) : "N/A"}</div>
      </motion.div>
    </motion.div>
  );
}
'''

with open("components/movie/MovieCard.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))