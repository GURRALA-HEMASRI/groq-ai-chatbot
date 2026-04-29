// src/pages/Home.jsx

import React from "react";
import Navbar from "../components/Navbar";
import ChatBox from "../components/ChatBox";
import Footer from "../components/Footer";

function Home({ theme, toggleTheme }) {
  return (
    <div className="app-container">
      <Navbar theme={theme} toggleTheme={toggleTheme} />
      <ChatBox />
      <Footer />
    </div>
  );
}

export default Home;