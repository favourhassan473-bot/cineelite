import axios from "axios";
import { tmdb } from "../../../lib/tmdb";

export default async function handler(req, res) {
  if (req.method !== "GET")
    return res.status(405).json({ message: "Method not allowed" });
  try {
    const response = await axios.get(tmdb.getTrending());
    res.status(200).json(response.data);
  } catch (error) {
    res
      .status(500)
      .json({
        message: "Failed to fetch trending movies",
        error: error.message,
      });
  }
}
