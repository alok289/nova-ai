/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "#0b0e14",
        sidebar: "#17191e",
        accent: "#00d2ff",
      }
    },
  },
  plugins: [],
}
