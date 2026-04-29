// src/App.jsx

import React, { useState, useEffect } from "react";
import Home from "./pages/Home";

function App() {
  const [theme, setTheme] = useState("dark");

  useEffect(() => {
    document.body.className = theme;
  }, [theme]);

  const toggleTheme = () => {
    setTheme(theme === "dark" ? "light" : "dark");
  };

  return <Home theme={theme} toggleTheme={toggleTheme} />;
}

export default App;