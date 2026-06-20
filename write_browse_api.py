content = '''import axios from "axios";
import { tmdb } from "../../../lib/tmdb";

export default async function handler(req, res) {
  if (req.method !== "GET") return res.status(405).json({ message: "Method not allowed" });
  const { genreId, page } = req.query;
  try {
    let url;
    if (genreId) {
      url = tmdb.getByGenre(genreId) + "&page=" + (page || 1);
    } else {
      url = tmdb.getPopular() + "&page=" + (page || 1);
    }
    const response = await axios.get(url);
    res.status(200).json(response.data);
  } catch (error) {
    res.status(500).json({ message: "Failed to fetch movies", error: error.message });
  }
}
'''

with open("pages/api/movies/browse.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Done! Size:", len(content))