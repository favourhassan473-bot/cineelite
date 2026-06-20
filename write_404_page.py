content = '''import { useRouter } from "next/router";
import Layout from "../components/layout/Layout";

export default function Custom404() {
  const router = useRouter();

  const s = {
    page: { minHeight: "80vh", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", textAlign: "center", padding: "2rem" },
    code: { color: "#e50914", fontSize: "6rem", fontWeight: "700", lineHeight: 1, marginBottom: "1rem" },
    title: { color: "#fff", fontSize: "1.5rem", fontWeight: "600", marginBottom: "0.75rem" },
    subtitle: { color: "#999", fontSize: "1rem", marginBottom: "2rem", maxWidth: "400px" },
    btn: { backgroundColor: "#e50914", color: "#fff", border: "none", padding: "0.85rem 2rem", borderRadius: "8px", fontSize: "1rem", fontWeight: "600", cursor: "pointer" },
  };

  return (
    <Layout>
      <div style={s.page}>
        <div style={s.code}>404</div>
        <div style={s.title}>This page lost the plot</div>
        <p style={s.subtitle}>The page you are looking for does not exist or may have been moved.</p>
        <button style={s.btn} onClick={() => router.push("/")}>Back to Home</button>
      </div>
    </Layout>
  );
}
'''

with open("pages/404.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))