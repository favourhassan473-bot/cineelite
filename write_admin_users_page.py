content = '''import { useSession } from "next-auth/react";
import { useRouter } from "next/router";
import { useState, useEffect } from "react";
import Layout from "../../components/layout/Layout";

function AdminUsersContent() {
  const { data: session } = useSession();
  const router = useRouter();
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (session && session.user.role !== "admin") { router.push("/"); return; }
    if (session) fetchUsers();
  }, [session]);

  const fetchUsers = async () => {
    const res = await fetch("/api/admin/users");
    const data = await res.json();
    setUsers(data.users || []);
    setLoading(false);
  };

  const deleteUser = async (userId) => {
    if (!confirm("Delete this user?")) return;
    const res = await fetch("/api/admin/users", {
      method: "DELETE",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ userId }),
    });
    const data = await res.json();
    if (res.ok) {
      setUsers(users.filter(u => u._id !== userId));
    } else {
      alert(data.message);
    }
  };

  const toggleRole = async (userId, currentRole) => {
    const newRole = currentRole === "admin" ? "user" : "admin";
    await fetch("/api/admin/users", {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ userId, role: newRole }),
    });
    setUsers(users.map(u => u._id === userId ? { ...u, role: newRole } : u));
  };

  const s = {
    page: { paddingTop: "6rem", padding: "6rem 3rem 3rem", minHeight: "100vh" },
    title: { color: "#fff", fontSize: "2rem", fontWeight: "700", marginBottom: "1.5rem" },
    table: { width: "100%", borderCollapse: "collapse" },
    th: { textAlign: "left", color: "#999", fontSize: "0.85rem", padding: "0.75rem", borderBottom: "1px solid #333" },
    td: { color: "#ccc", padding: "0.75rem", borderBottom: "1px solid #222", fontSize: "0.9rem" },
    badge: (isAdmin) => ({ backgroundColor: isAdmin ? "#e5091420" : "#33333340", color: isAdmin ? "#e50914" : "#999", padding: "0.25rem 0.75rem", borderRadius: "12px", fontSize: "0.8rem", fontWeight: "600" }),
    btn: { backgroundColor: "transparent", border: "1px solid #444", color: "#ccc", padding: "0.4rem 0.9rem", borderRadius: "6px", cursor: "pointer", fontSize: "0.8rem", marginRight: "0.5rem" },
    deleteBtn: { backgroundColor: "transparent", border: "1px solid #e50914", color: "#e50914", padding: "0.4rem 0.9rem", borderRadius: "6px", cursor: "pointer", fontSize: "0.8rem" },
  };

  if (loading) return <div style={{ color: "#ccc", paddingTop: "8rem", textAlign: "center" }}>Loading users...</div>;

  return (
    <div style={s.page}>
      <h1 style={s.title}>Manage Users ({users.length})</h1>
      <table style={s.table}>
        <thead>
          <tr>
            <th style={s.th}>Name</th>
            <th style={s.th}>Email</th>
            <th style={s.th}>Role</th>
            <th style={s.th}>Actions</th>
          </tr>
        </thead>
        <tbody>
          {users.map(user => (
            <tr key={user._id}>
              <td style={s.td}>{user.name}</td>
              <td style={s.td}>{user.email}</td>
              <td style={s.td}><span style={s.badge(user.role === "admin")}>{user.role}</span></td>
              <td style={s.td}>
                <button style={s.btn} onClick={() => toggleRole(user._id, user.role)}>
                  {user.role === "admin" ? "Demote" : "Promote"}
                </button>
                <button style={s.deleteBtn} onClick={() => deleteUser(user._id)}>Delete</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default function AdminUsers() {
  return (
    <Layout>
      <AdminUsersContent />
    </Layout>
  );
}
'''

with open("pages/admin/users.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))