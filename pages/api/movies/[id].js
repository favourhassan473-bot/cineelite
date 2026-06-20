import axios from "axios";
import { tmdb } from "../../../lib/tmdb";

export default async function handler(req, res) {
  if (req.method !== "GET") return res.status(405).json({ message: "Method not allowed" });
  const { id } = req.query;
  try {
    const response = await axios.get(tmdb.getMovieDetails(id));
    res.status(200).json(response.data);
  } catch (error) {
    res.status(500).json({ message: "Failed to fetch movie details", error: error.message });
  }
}
