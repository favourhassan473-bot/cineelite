content = '''import Layout from "../components/layout/Layout";
import HeroBanner from "../components/movie/HeroBanner";
import MovieRow from "../components/movie/MovieRow";

export default function Home({ trending, popular, topRated }) {
  const hero = trending && trending[0];

  const emptyStyle = { color: "#666", textAlign: "center", padding: "4rem 2rem", fontSize: "1rem" };

  if (!trending || trending.length === 0) {
    return (
      <Layout>
        <div style={emptyStyle}>
          <p>Unable to load movies right now.</p>
          <p style={{ fontSize: "0.85rem", marginTop: "0.5rem" }}>Please check your connection and try again.</p>
        </div>
      </Layout>
    );
  }

  return (
    <Layout>
      <HeroBanner movie={hero} />
      <div style={{ marginTop: "-4rem", position: "relative", zIndex: 10 }}>
        <MovieRow title="Trending This Week" movies={trending || []} />
        <MovieRow title="Popular Movies" movies={popular || []} />
        <MovieRow title="Top Rated" movies={topRated || []} />
      </div>
    </Layout>
  );
}

export async function getServerSideProps({ req }) {
  try {
    const protocol = req.headers["x-forwarded-proto"] || "http";
    const base = protocol + "://" + req.headers.host;

    const [t, p, r] = await Promise.all([
      fetch(base + "/api/movies/trending").then(res => res.json()),
      fetch(base + "/api/movies/popular").then(res => res.json()),
      fetch(base + "/api/movies/toprated").then(res => res.json()),
    ]);
    return {
      props: {
        trending: t.results || [],
        popular: p.results || [],
        topRated: r.results || [],
      },
    };
  } catch (err) {
    return { props: { trending: [], popular: [], topRated: [] } };
  }
}
'''

with open("pages/index.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))