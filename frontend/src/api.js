// src/api.js

export const sendMessage = async (message) => {
  try {
    const res = await fetch("http://localhost:5000/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ message }),
    });

    const data = await res.json();
    return data.reply;
  } catch (error) {
    return "Server Error ❌";
  }
};