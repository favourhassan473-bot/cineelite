import { useState } from "react";
import { signIn } from "next-auth/react";
import { useRouter } from "next/router";

export default function Login() {
  const router = useRouter();
  const [isRegister, setIsRegister] = useState(false);
  const [form, setForm] = useState({ name: "", email: "", password: "" });
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleChange = (e) =>
    setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);

    if (isRegister) {
      const res = await fetch("/api/user/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(form),
      });
      const data = await res.json();
      if (!res.ok) {
        setError(data.message);
        setLoading(false);
        return;
      }
    }

    const result = await signIn("credentials", {
      redirect: false,
      email: form.email,
      password: form.password,
    });

    setLoading(false);
    if (result.error) {
      setError(result.error);
      return;
    }
    router.push("/");
  };

  const styles = {
    page: {
      backgroundColor: "#0a0a0a",
      minHeight: "100vh",
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      fontFamily: "Arial, sans-serif",
    },
    card: {
      backgroundColor: "#1a1a1a",
      padding: "2.5rem",
      borderRadius: "12px",
      width: "100%",
      maxWidth: "420px",
      border: "1px solid #333",
    },
    logo: {
      color: "#e50914",
      fontSize: "2rem",
      fontWeight: "700",
      textAlign: "center",
      marginBottom: "0.5rem",
    },
    subtitle: {
      color: "#999",
      textAlign: "center",
      marginBottom: "2rem",
      fontSize: "0.9rem",
    },
    label: {
      display: "block",
      color: "#ccc",
      marginBottom: "0.4rem",
      fontSize: "0.9rem",
    },
    input: {
      width: "100%",
      padding: "0.75rem 1rem",
      backgroundColor: "#2a2a2a",
      border: "1px solid #444",
      borderRadius: "8px",
      color: "#fff",
      fontSize: "1rem",
      marginBottom: "1rem",
      boxSizing: "border-box",
      outline: "none",
    },
    button: {
      width: "100%",
      padding: "0.85rem",
      backgroundColor: "#e50914",
      color: "#fff",
      border: "none",
      borderRadius: "8px",
      fontSize: "1rem",
      fontWeight: "600",
      cursor: "pointer",
      marginTop: "0.5rem",
    },
    toggle: {
      textAlign: "center",
      marginTop: "1.5rem",
      color: "#999",
      fontSize: "0.9rem",
    },
    toggleBtn: {
      color: "#e50914",
      background: "none",
      border: "none",
      cursor: "pointer",
      fontWeight: "600",
      fontSize: "0.9rem",
    },
    error: {
      backgroundColor: "#3a1a1a",
      color: "#ff6b6b",
      padding: "0.75rem",
      borderRadius: "8px",
      marginBottom: "1rem",
      fontSize: "0.9rem",
      textAlign: "center",
    },
  };

  return (
    <div style={styles.page}>
      <div style={styles.card}>
        <div style={styles.logo}>CineElite</div>
        <div style={styles.subtitle}>
          {isRegister ? "Create your account" : "Welcome back"}
        </div>

        {error && <div style={styles.error}>{error}</div>}

        <form onSubmit={handleSubmit}>
          {isRegister && (
            <>
              <label style={styles.label}>Name</label>
              <input
                style={styles.input}
                name="name"
                placeholder="Your name"
                value={form.name}
                onChange={handleChange}
                required
              />
            </>
          )}
          <label style={styles.label}>Email</label>
          <input
            style={styles.input}
            name="email"
            type="email"
            placeholder="you@email.com"
            value={form.email}
            onChange={handleChange}
            required
          />
          <label style={styles.label}>Password</label>
          <input
            style={styles.input}
            name="password"
            type="password"
            placeholder="••••••••"
            value={form.password}
            onChange={handleChange}
            required
          />
          <button style={styles.button} type="submit" disabled={loading}>
            {loading
              ? "Please wait..."
              : isRegister
                ? "Create Account"
                : "Sign In"}
          </button>
        </form>

        <div style={styles.toggle}>
          {isRegister ? "Already have an account? " : "Don't have an account? "}
          <button
            style={styles.toggleBtn}
            onClick={() => {
              setIsRegister(!isRegister);
              setError("");
            }}
          >
            {isRegister ? "Sign In" : "Register"}
          </button>
        </div>
      </div>
    </div>
  );
}
