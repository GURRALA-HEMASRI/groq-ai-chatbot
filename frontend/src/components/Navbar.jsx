// src/components/Navbar.jsx

import React from "react";

function Navbar({ theme, toggleTheme }) {
  return (
    <nav className="navbar">
      <h1>groq Chatbot</h1>
      <button onClick={toggleTheme} className="theme-btn">
        {theme === "dark" ? "☀ Light" : "🌙 Dark"}
      </button>
    </nav>
  );
}

export default Navbar;