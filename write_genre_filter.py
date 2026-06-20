content = '''export default function GenreFilter({ genres, selectedGenre, onSelect }) {
  const s = {
    wrapper: { display: "flex", gap: "0.75rem", flexWrap: "wrap", marginBottom: "2rem" },
    chip: (active) => ({
      padding: "0.5rem 1.25rem",
      borderRadius: "20px",
      border: active ? "1px solid #e50914" : "1px solid #444",
      backgroundColor: active ? "#e50914" : "transparent",
      color: active ? "#fff" : "#ccc",
      fontSize: "0.9rem",
      cursor: "pointer",
      fontWeight: active ? "600" : "400",
      transition: "all 0.2s ease",
    }),
  };

  return (
    <div style={s.wrapper}>
      <button style={s.chip(!selectedGenre)} onClick={() => onSelect(null)}>
        All
      </button>
      {genres.map(genre => (
        <button
          key={genre.id}
          style={s.chip(selectedGenre === genre.id)}
          onClick={() => onSelect(genre.id)}
        >
          {genre.name}
        </button>
      ))}
    </div>
  );
}
'''

with open("components/ui/GenreFilter.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))