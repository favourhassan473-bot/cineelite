content = '''import { getServerSession } from "next-auth/next";
import dbConnect from "../../../lib/dbConnect";
import Review from "../../../models/Review";
import { authOptions } from "../auth/[...nextauth]";

export default async function handler(req, res) {
  const session = await getServerSession(req, res, authOptions);
  if (!session || session.user.role !== "admin") {
    return res.status(403).json({ message: "Admin access required" });
  }

  await dbConnect();

  if (req.method === "GET") {
    const reviews = await Review.find().sort({ createdAt: -1 });
    return res.status(200).json({ reviews });
  }

  if (req.method === "DELETE") {
    const { reviewId } = req.body;
    await Review.findByIdAndDelete(reviewId);
    return res.status(200).json({ message: "Review deleted" });
  }

  res.status(405).json({ message: "Method not allowed" });
}
'''

with open("pages/api/admin/reviews.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))