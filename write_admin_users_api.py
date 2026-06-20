content = '''import { getServerSession } from "next-auth/next";
import dbConnect from "../../../lib/dbConnect";
import User from "../../../models/User";
import { authOptions } from "../auth/[...nextauth]";

export default async function handler(req, res) {
  const session = await getServerSession(req, res, authOptions);
  if (!session || session.user.role !== "admin") {
    return res.status(403).json({ message: "Admin access required" });
  }

  await dbConnect();

  if (req.method === "GET") {
    const users = await User.find().select("-password").sort({ createdAt: -1 });
    return res.status(200).json({ users });
  }

  if (req.method === "DELETE") {
    const { userId } = req.body;
    if (userId === session.user.id) {
      return res.status(400).json({ message: "Cannot delete your own account" });
    }
    await User.findByIdAndDelete(userId);
    return res.status(200).json({ message: "User deleted" });
  }

  if (req.method === "PATCH") {
    const { userId, role } = req.body;
    await User.findByIdAndUpdate(userId, { role });
    return res.status(200).json({ message: "User role updated" });
  }

  res.status(405).json({ message: "Method not allowed" });
}
'''

with open("pages/api/admin/users.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))