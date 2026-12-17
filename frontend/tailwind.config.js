/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  darkMode: "class",
  theme: {
    extend: {
      // TODO: replace with the token set extracted from the Stitch project's
      // `tailwind.config` block (colors, fontFamily, spacing, borderRadius).
      // Flag colours must map to the four statuses in blueprint §7:
      // Normal / Review / Priority Review / Insufficient Data.
      colors: {},
      fontFamily: {},
      borderRadius: {},
    },
  },
  plugins: [],
};
