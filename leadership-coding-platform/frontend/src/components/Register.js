import React, { useState } from "react";

function Register({ onRegister }) {
  const [username, setUsername] = useState("");
  const [message, setMessage] = useState("");

  const handleRegister = async (e) => {
    e.preventDefault();
    const formData = new FormData();
    formData.append("username", username);
    const res = await fetch("http://127.0.0.1:8000/register", {
      method: "POST",
      body: formData,
    });
    const data = await res.json();
    setMessage(data.message);
    if (data.username) onRegister(data.username);
  };

  return (
    <form onSubmit={handleRegister}>
      <h2>Register</h2>
      <input
        type="text"
        placeholder="Enter username"
        value={username}
        onChange={e => setUsername(e.target.value)}
        required
      />
      <button type="submit">Register</button>
      <div>{message}</div>
    </form>
  );
}

export default Register;