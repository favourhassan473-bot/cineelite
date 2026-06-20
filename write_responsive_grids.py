import re

# Browse page - tighten grid for mobile
with open("pages/browse.js", "r", encoding="utf-8") as f:
    browse = f.read()
browse = browse.replace(
    'page: { paddingTop: "6rem", padding: "6rem 3rem 3rem", minHeight: "100vh" },',
    'page: { paddingTop: "6rem", padding: "6rem 1.25rem 2rem", minHeight: "100vh" },'
)
browse = browse.replace(
    'grid: { display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(180px, 1fr))", gap: "1.5rem", marginBottom: "2rem" },',
    'grid: { display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(130px, 1fr))", gap: "1rem", marginBottom: "2rem" },'
)
with open("pages/browse.js", "w", encoding="utf-8") as f:
    f.write(browse)

# Search page
with open("pages/search.js", "r", encoding="utf-8") as f:
    search = f.read()
search = search.replace(
    'header: { padding: "0 3rem 2rem", maxWidth: "800px", margin: "0 auto" },',
    'header: { padding: "0 1.25rem 2rem", maxWidth: "800px", margin: "0 auto" },'
)
search = search.replace(
    'results: { padding: "0 3rem", maxWidth: "1400px", margin: "0 auto" },',
    'results: { padding: "0 1.25rem", maxWidth: "1400px", margin: "0 auto" },'
)
search = search.replace(
    'grid: { display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(160px, 1fr))", gap: "1.25rem" },',
    'grid: { display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(130px, 1fr))", gap: "1rem" },'
)
search = search.replace(
    'form: { display: "flex", gap: "1rem" },',
    'form: { display: "flex", gap: "0.75rem", flexWrap: "wrap" },'
)
with open("pages/search.js", "w", encoding="utf-8") as f:
    f.write(search)

# Watchlist page
with open("pages/watchlist.js", "r", encoding="utf-8") as f:
    watchlist = f.read()
watchlist = watchlist.replace(
    'page: { paddingTop: "6rem", minHeight: "100vh", padding: "6rem 3rem 3rem" },',
    'page: { paddingTop: "6rem", minHeight: "100vh", padding: "6rem 1.25rem 2rem" },'
)
watchlist = watchlist.replace(
    'grid: { display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(180px, 1fr))", gap: "1.5rem" },',
    'grid: { display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(130px, 1fr))", gap: "1rem" },'
)
with open("pages/watchlist.js", "w", encoding="utf-8") as f:
    f.write(watchlist)

# Movie detail page - responsive padding
with open("pages/movies/[id].js", "r", encoding="utf-8") as f:
    detail = f.read()
detail = detail.replace(
    'content: { padding: "2rem 3rem", maxWidth: "1200px", margin: "0 auto" },',
    'content: { padding: "2rem 1.25rem", maxWidth: "1200px", margin: "0 auto" },'
)
detail = detail.replace(
    'topSection: { display: "flex", gap: "2.5rem", marginTop: "-8rem", position: "relative", zIndex: 10, flexWrap: "wrap" },',
    'topSection: { display: "flex", gap: "1.5rem", marginTop: "-6rem", position: "relative", zIndex: 10, flexWrap: "wrap" },'
)
detail = detail.replace(
    'poster: { width: "220px", height: "330px", objectFit: "cover", borderRadius: "12px", flexShrink: 0, border: "3px solid #333" },',
    'poster: { width: "160px", height: "240px", objectFit: "cover", borderRadius: "12px", flexShrink: 0, border: "3px solid #333" },'
)
detail = detail.replace(
    'info: { flex: 1, minWidth: "280px", paddingTop: "8rem" },',
    'info: { flex: 1, minWidth: "240px", paddingTop: "1rem" },'
)
detail = detail.replace(
    'title: { color: "#fff", fontSize: "2.5rem", fontWeight: "700", marginBottom: "0.5rem" },',
    'title: { color: "#fff", fontSize: "clamp(1.4rem, 5vw, 2.5rem)", fontWeight: "700", marginBottom: "0.5rem" },'
)
with open("pages/movies/[id].js", "w", encoding="utf-8") as f:
    f.write(detail)

# Admin pages - responsive padding
for path in ["pages/admin/index.js", "pages/admin/users.js", "pages/admin/reviews.js"]:
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    content = content.replace(
        'page: { paddingTop: "6rem", padding: "6rem 3rem 3rem", minHeight: "100vh" },',
        'page: { paddingTop: "6rem", padding: "6rem 1.25rem 2rem", minHeight: "100vh", overflowX: "auto" },'
    )
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("All responsive fixes applied!")