import bcrypt from "bcryptjs";
import dbConnect from "../../../lib/dbConnect";
import User from "../../../models/User";

export default async function handler(req, res) {
  try {
    await dbConnect();

    const existing = await User.findOne({ email: "admin@cineelite.com" });
    if (existing)
      return res.status(200).json({ message: "Admin already exists" });

    const hashed = await bcrypt.hash("admin123456", 12);
    await User.create({
      name: "Admin",
      email: "admin@cineelite.com",
      password: hashed,
      role: "admin",
    });

    res.status(201).json({
      message: "Admin created!",
      email: "admin@cineelite.com",
      password: "admin123456",
    });
  } catch (error) {
    res.status(500).json({ message: "Seed failed", error: error.message });
  }
}
