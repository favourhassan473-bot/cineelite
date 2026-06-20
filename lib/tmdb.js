const API_KEY = process.env.TMDB_API_KEY;
const BASE_URL = process.env.TMDB_BASE_URL;

export const tmdb = {
  getTrending: () => BASE_URL + "/trending/movie/week?api_key=" + API_KEY,
  getPopular: () => BASE_URL + "/movie/popular?api_key=" + API_KEY,
  getTopRated: () => BASE_URL + "/movie/top_rated?api_key=" + API_KEY,
  getUpcoming: () => BASE_URL + "/movie/upcoming?api_key=" + API_KEY,
  getMovieDetails: (id) =>
    BASE_URL +
    "/movie/" +
    id +
    "?api_key=" +
    API_KEY +
    "&append_to_response=videos,credits",
  searchMovies: (query) =>
    BASE_URL +
    "/search/movie?api_key=" +
    API_KEY +
    "&query=" +
    encodeURIComponent(query),
  getGenres: () => BASE_URL + "/genre/movie/list?api_key=" + API_KEY,
  getByGenre: (genreId) =>
    BASE_URL +
    "/discover/movie?api_key=" +
    API_KEY +
    "&with_genres=" +
    genreId +
    "&sort_by=popularity.desc",
  imageUrl: (path, size) =>
    path
      ? "https://image.tmdb.org/t/p/" + (size || "w500") + path
      : "/placeholder.jpg",
};
