watchlist = '''import { getServerSession } from "next-auth/next";
import dbConnect from "../../../lib/dbConnect";
import Watchlist from "../../../models/Watchlist";
import { authOptions } from "../auth/[...nextauth]";

export default async function handler(req, res) {
  const session = await getServerSession(req, res, authOptions);
  if (!session) return res.status(401).json({ message: "Please sign in" });

  await dbConnect();
  const userId = session.user.id;

  if (req.method === "GET") {
    const items = await Watchlist.find({ userId }).sort({ createdAt: -1 });
    return res.status(200).json({ items });
  }

  if (req.method === "POST") {
    const { movieId, title, posterPath, overview, releaseDate, voteAverage } = req.body;
    try {
      const existing = await Watchlist.findOne({ userId, movieId });
      if (existing) return res.status(400).json({ message: "Already in watchlist" });
      await Watchlist.create({ userId, movieId, title, posterPath, overview, releaseDate, voteAverage });
      return res.status(201).json({ message: "Added to watchlist!" });
    } catch (err) {
      return res.status(500).json({ message: "Failed to add", error: err.message });
    }
  }

  if (req.method === "DELETE") {
    const { movieId } = req.body;
    await Watchlist.findOneAndDelete({ userId, movieId });
    return res.status(200).json({ message: "Removed from watchlist" });
  }

  res.status(405).json({ message: "Method not allowed" });
}
'''

reviews = '''import { getServerSession } from "next-auth/next";
import dbConnect from "../../../lib/dbConnect";
import Review from "../../../models/Review";
import { authOptions } from "../auth/[...nextauth]";

export default async function handler(req, res) {
  await dbConnect();

  if (req.method === "GET") {
    const { movieId } = req.query;
    const reviews = await Review.find({ movieId }).sort({ createdAt: -1 });
    return res.status(200).json({ reviews });
  }

  const session = await getServerSession(req, res, authOptions);
  if (!session) return res.status(401).json({ message: "Please sign in" });

  if (req.method === "POST") {
    const { movieId, movieTitle, rating, comment } = req.body;
    if (!comment || !rating) return res.status(400).json({ message: "Rating and comment required" });
    try {
      const existing = await Review.findOne({ userId: session.user.id, movieId });
      if (existing) return res.status(400).json({ message: "You already reviewed this movie" });
      await Review.create({ userId: session.user.id, movieId, movieTitle, rating, comment, userName: session.user.name });
      return res.status(201).json({ message: "Review submitted!" });
    } catch (err) {
      return res.status(500).json({ message: "Failed to submit review", error: err.message });
    }
  }

  res.status(405).json({ message: "Method not allowed" });
}
'''

with open("pages/api/watchlist/index.js", "w", encoding="utf-8") as f:
    f.write(watchlist)

with open("pages/api/reviews/index.js", "w", encoding="utf-8") as f:
    f.write(reviews)

print("Done!")