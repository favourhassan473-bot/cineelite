content = '''export default function Spinner({ fullPage }) {
  const s = {
    wrapper: fullPage
      ? { minHeight: "70vh", display: "flex", alignItems: "center", justifyContent: "center" }
      : { display: "flex", alignItems: "center", justifyContent: "center", padding: "2rem" },
    spinner: {
      width: "40px",
      height: "40px",
      border: "3px solid #333",
      borderTopColor: "#e50914",
      borderRadius: "50%",
      animation: "spin 0.8s linear infinite",
    },
  };

  return (
    <div style={s.wrapper}>
      <style>{"@keyframes spin { to { transform: rotate(360deg); } }"}</style>
      <div style={s.spinner} />
    </div>
  );
}
'''

with open("components/ui/Spinner.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))