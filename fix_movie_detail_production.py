with open("pages/movies/[id].js", "r", encoding="utf-8") as f:
    content = f.read()

old = '''export async function getServerSideProps({ params }) {
  try {
    const res = await fetch("http://localhost:3000/api/movies/" + params.id);
    const movie = await res.json();
    if (!res.ok) return { props: { error: true } };
    return { props: { movie } };
  } catch (err) {
    return { props: { error: true } };
  }
}'''

new = '''export async function getServerSideProps({ params, req }) {
  try {
    const protocol = req.headers["x-forwarded-proto"] || "http";
    const base = protocol + "://" + req.headers.host;
    const res = await fetch(base + "/api/movies/" + params.id);
    const movie = await res.json();
    if (!res.ok) return { props: { error: true } };
    return { props: { movie } };
  } catch (err) {
    return { props: { error: true } };
  }
}'''

content = content.replace(old, new)

with open("pages/movies/[id].js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done!")