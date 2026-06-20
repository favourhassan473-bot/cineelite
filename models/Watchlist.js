import mongoose from "mongoose";

delete mongoose.models.Watchlist;

const WatchlistSchema = new mongoose.Schema(
  {
    userId: {
      type: mongoose.Schema.Types.ObjectId,
      ref: "User",
      required: true,
    },
    movieId: {
      type: Number,
      required: true,
    },
    title: {
      type: String,
      required: true,
    },
    posterPath: {
      type: String,
      default: "",
    },
    overview: {
      type: String,
      default: "",
    },
    releaseDate: {
      type: String,
      default: "",
    },
    voteAverage: {
      type: Number,
      default: 0,
    },
  },
  { timestamps: true },
);

WatchlistSchema.index({ userId: 1, movieId: 1 }, { unique: true });

export default mongoose.models.Watchlist ||
  mongoose.model("Watchlist", WatchlistSchema);
