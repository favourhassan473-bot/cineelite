content = '''import { useRouter } from "next/router";
import { motion } from "framer-motion";

export default function HeroBanner({ movie }) {
  const router = useRouter();

  if (!movie) return null;

  const backdropUrl = movie.backdrop_path
    ? "https://image.tmdb.org/t/p/original" + movie.backdrop_path
    : null;

  const s = {
    hero: { position: "relative", height: "70vh", minHeight: "420px", display: "flex", alignItems: "flex-end", paddingBottom: "4rem", paddingLeft: "1.5rem", paddingRight: "1.5rem", overflow: "hidden" },
    bg: { position: "absolute", inset: 0, backgroundImage: backdropUrl ? "url(" + backdropUrl + ")" : "none", backgroundSize: "cover", backgroundPosition: "center top", backgroundColor: "#1a1a1a" },
    overlay: { position: "absolute", inset: 0, background: "linear-gradient(to right, rgba(0,0,0,0.85) 50%, transparent), linear-gradient(to top, rgba(0,0,0,0.95) 20%, transparent 60%)" },
    content: { position: "relative", zIndex: 1, maxWidth: "550px", width: "100%" },
    title: { color: "#fff", fontSize: "clamp(1.6rem, 5vw, 3rem)", fontWeight: "700", marginBottom: "0.75rem", lineHeight: 1.1 },
    overview: { color: "#ccc", fontSize: "0.9rem", lineHeight: 1.6, marginBottom: "1.25rem", display: "-webkit-box", WebkitLineClamp: 3, WebkitBoxOrient: "vertical", overflow: "hidden" },
    buttons: { display: "flex", gap: "0.75rem", flexWrap: "wrap" },
    playBtn: { backgroundColor: "#fff", color: "#000", border: "none", padding: "0.7rem 1.5rem", borderRadius: "6px", fontSize: "0.9rem", fontWeight: "700", cursor: "pointer" },
    infoBtn: { backgroundColor: "rgba(255,255,255,0.2)", color: "#fff", border: "none", padding: "0.7rem 1.5rem", borderRadius: "6px", fontSize: "0.9rem", fontWeight: "600", cursor: "pointer" },
    badge: { display: "inline-block", backgroundColor: "#e50914", color: "#fff", padding: "0.2rem 0.65rem", borderRadius: "4px", fontSize: "0.75rem", fontWeight: "700", marginBottom: "0.75rem" },
  };

  return (
    <div style={s.hero}>
      <div style={s.bg} />
      <div style={s.overlay} />
      <motion.div
        style={s.content}
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
      >
        <div style={s.badge}>Trending Now</div>
        <h1 style={s.title}>{movie.title}</h1>
        <p style={s.overview}>{movie.overview}</p>
        <div style={s.buttons}>
          <button style={s.playBtn} onClick={() => router.push("/movies/" + movie.id)}>
            Watch Now
          </button>
          <button style={s.infoBtn} onClick={() => router.push("/movies/" + movie.id)}>
            More Info
          </button>
        </div>
      </motion.div>
    </div>
  );
}
'''

with open("components/movie/HeroBanner.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))