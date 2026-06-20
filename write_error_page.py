content = '''import { useRouter } from "next/router";

function Error({ statusCode }) {
  const router = useRouter();

  const s = {
    page: { backgroundColor: "#0a0a0a", minHeight: "100vh", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", textAlign: "center", padding: "2rem", fontFamily: "Arial, sans-serif" },
    code: { color: "#e50914", fontSize: "5rem", fontWeight: "700", marginBottom: "1rem" },
    title: { color: "#fff", fontSize: "1.3rem", fontWeight: "600", marginBottom: "0.75rem" },
    subtitle: { color: "#999", fontSize: "0.95rem", marginBottom: "2rem" },
    btn: { backgroundColor: "#e50914", color: "#fff", border: "none", padding: "0.85rem 2rem", borderRadius: "8px", fontSize: "1rem", fontWeight: "600", cursor: "pointer" },
  };

  return (
    <div style={s.page}>
      <div style={s.code}>{statusCode || "Error"}</div>
      <div style={s.title}>Something went wrong</div>
      <p style={s.subtitle}>
        {statusCode === 404 ? "This page could not be found." : "An unexpected error occurred. Please try again."}
      </p>
      <button style={s.btn} onClick={() => router.push("/")}>Back to Home</button>
    </div>
  );
}

Error.getInitialProps = ({ res, err }) => {
  const statusCode = res ? res.statusCode : err ? err.statusCode : 404;
  return { statusCode };
};

export default Error;
'''

with open("pages/_error.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))