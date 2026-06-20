content = '''import { getServerSession } from "next-auth/next";
import dbConnect from "../../../lib/dbConnect";
import User from "../../../models/User";
import Review from "../../../models/Review";
import Watchlist from "../../../models/Watchlist";
import { authOptions } from "../auth/[...nextauth]";

export default async function handler(req, res) {
  const session = await getServerSession(req, res, authOptions);
  if (!session || session.user.role !== "admin") {
    return res.status(403).json({ message: "Admin access required" });
  }

  await dbConnect();

  const userCount = await User.countDocuments();
  const reviewCount = await Review.countDocuments();
  const watchlistCount = await Watchlist.countDocuments();
  const adminCount = await User.countDocuments({ role: "admin" });

  res.status(200).json({ userCount, reviewCount, watchlistCount, adminCount });
}
'''

with open("pages/api/admin/stats.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))