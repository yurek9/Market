/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./templates/**/*.html",
    "./apps/**/templates/**/*.html", // skanowanie szablonów w aplikacjach Django
    "./static/js/**/*.js",
    "./apps/**/*.py",
    "./market/**/*.py",
  ],
  darkMode: "class", // Kluczowe dla Twojego Dark Mode
  theme: {
    extend: {},
  },
  plugins: [],
};
