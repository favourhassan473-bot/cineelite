import axios from "axios";
import { tmdb } from "../../../lib/tmdb";

export default async function handler(req, res) {
  if (req.method !== "GET")
    return res.status(405).json({ message: "Method not allowed" });
  const { query } = req.query;
  if (!query)
    return res.status(400).json({ message: "Query parameter is required" });
  try {
    const response = await axios.get(tmdb.searchMovies(query));
    res.status(200).json(response.data);
  } catch (error) {
    res
      .status(500)
      .json({ message: "Failed to search movies", error: error.message });
  }
}
