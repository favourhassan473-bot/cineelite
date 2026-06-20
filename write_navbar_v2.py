content = '''import { useSession, signOut } from "next-auth/react";
import { useRouter } from "next/router";
import { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";

export default function Navbar() {
  const { data: session } = useSession();
  const router = useRouter();
  const [menuOpen, setMenuOpen] = useState(false);
  const [isMobile, setIsMobile] = useState(false);

  useEffect(() => {
    const checkSize = () => setIsMobile(window.innerWidth < 768);
    checkSize();
    window.addEventListener("resize", checkSize);
    return () => window.removeEventListener("resize", checkSize);
  }, []);

  const navigate = (path) => {
    router.push(path);
    setMenuOpen(false);
  };

  const s = {
    nav: { position: "fixed", top: 0, left: 0, right: 0, zIndex: 1000, padding: "0 1.5rem", height: "64px", display: "flex", alignItems: "center", justifyContent: "space-between", background: "linear-gradient(to bottom, rgba(0,0,0,0.95), transparent)" },
    logo: { color: "#e50914", fontSize: "1.5rem", fontWeight: "700", cursor: "pointer", letterSpacing: "-1px" },
    navLinks: { display: isMobile ? "none" : "flex", gap: "1.5rem", alignItems: "center" },
    link: { color: "#ccc", textDecoration: "none", fontSize: "0.95rem", cursor: "pointer", background: "none", border: "none" },
    btn: { backgroundColor: "#e50914", color: "#fff", border: "none", padding: "0.4rem 1rem", borderRadius: "4px", cursor: "pointer", fontSize: "0.9rem", fontWeight: "600" },
    userInfo: { color: "#ccc", fontSize: "0.85rem" },
    hamburger: { display: isMobile ? "block" : "none", background: "none", border: "none", color: "#fff", fontSize: "1.5rem", cursor: "pointer", padding: "0.25rem" },
    mobileMenu: { position: "fixed", top: "64px", left: 0, right: 0, backgroundColor: "#0a0a0a", borderTop: "1px solid #222", display: "flex", flexDirection: "column", padding: "1rem 1.5rem", gap: "0.25rem", zIndex: 999 },
    mobileLink: { color: "#ccc", background: "none", border: "none", textAlign: "left", padding: "0.85rem 0", fontSize: "1rem", borderBottom: "1px solid #1a1a1a", cursor: "pointer" },
  };

  return (
    <nav style={s.nav}>
      <div style={s.logo} onClick={() => navigate("/")}>CineElite</div>

      <div style={s.navLinks}>
        <button style={s.link} onClick={() => navigate("/")}>Home</button>
        <button style={s.link} onClick={() => navigate("/browse")}>Browse</button>
        <button style={s.link} onClick={() => navigate("/search")}>Search</button>
        {session && <button style={s.link} onClick={() => navigate("/watchlist")}>Watchlist</button>}
        {session && session.user.role === "admin" && <button style={s.link} onClick={() => navigate("/admin")}>Admin</button>}
        {session ? (
          <>
            <span style={s.userInfo}>Hi, {session.user.name}</span>
            <button style={s.btn} onClick={() => signOut({ callbackUrl: "/login" })}>Sign Out</button>
          </>
        ) : (
          <button style={s.btn} onClick={() => navigate("/login")}>Sign In</button>
        )}
      </div>

      <button style={s.hamburger} onClick={() => setMenuOpen(!menuOpen)}>
        {menuOpen ? "\\u2715" : "\\u2630"}
      </button>

      <AnimatePresence>
        {menuOpen && isMobile && (
          <motion.div
            style={s.mobileMenu}
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            transition={{ duration: 0.2 }}
          >
            <button style={s.mobileLink} onClick={() => navigate("/")}>Home</button>
            <button style={s.mobileLink} onClick={() => navigate("/browse")}>Browse</button>
            <button style={s.mobileLink} onClick={() => navigate("/search")}>Search</button>
            {session && <button style={s.mobileLink} onClick={() => navigate("/watchlist")}>Watchlist</button>}
            {session && session.user.role === "admin" && <button style={s.mobileLink} onClick={() => navigate("/admin")}>Admin</button>}
            {session ? (
              <button style={{ ...s.mobileLink, color: "#e50914" }} onClick={() => signOut({ callbackUrl: "/login" })}>Sign Out</button>
            ) : (
              <button style={{ ...s.mobileLink, color: "#e50914" }} onClick={() => navigate("/login")}>Sign In</button>
            )}
          </motion.div>
        )}
      </AnimatePresence>
    </nav>
  );
}
'''

with open("components/layout/Navbar.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))