content = '''import { useRef } from "react";

export default function MovieRow({ title, movies }) {
  const rowRef = useRef(null);

  const scroll = (direction) => {
    if (rowRef.current) {
      rowRef.current.scrollBy({ left: direction === "left" ? -600 : 600, behavior: "smooth" });
    }
  };

  const s = {
    section: { marginBottom: "2.5rem", padding: "0 1.25rem" },
    header: { display: "flex", alignItems: "center", justifyContent: "space-between", marginBottom: "1rem" },
    title: { color: "#fff", fontSize: "1.15rem", fontWeight: "700" },
    controls: { display: "flex", gap: "0.5rem" },
    btn: { backgroundColor: "rgba(255,255,255,0.1)", color: "#fff", border: "1px solid #444", borderRadius: "50%", width: "32px", height: "32px", cursor: "pointer", fontSize: "1rem", display: "flex", alignItems: "center", justifyContent: "center" },
    row: { display: "flex", gap: "10px", overflowX: "auto", scrollbarWidth: "none", msOverflowStyle: "none", paddingBottom: "0.5rem" },
    cardWrap: { flexShrink: 0, width: "140px" },
  };

  return (
    <div style={s.section}>
      <div style={s.header}>
        <h2 style={s.title}>{title}</h2>
        <div style={s.controls}>
          <button style={s.btn} onClick={() => scroll("left")}>{"\\u2039"}</button>
          <button style={s.btn} onClick={() => scroll("right")}>{"\\u203a"}</button>
        </div>
      </div>
      <div ref={rowRef} style={s.row}>
        {movies.map((movie) => {
          const MovieCard = require("./MovieCard").default;
          return (
            <div key={movie.id} style={s.cardWrap}>
              <MovieCard movie={movie} />
            </div>
          );
        })}
      </div>
    </div>
  );
}
'''

with open("components/movie/MovieRow.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))