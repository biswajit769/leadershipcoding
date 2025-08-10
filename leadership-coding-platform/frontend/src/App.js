import React, { useState } from "react";
import Register from "./components/Register";
import ModuleList from "./components/ModuleList";
import Progress from "./components/Progress";

function App() {
  const [username, setUsername] = useState(null);

  return (
    <div>
      <h1>Leadership Coding Platform</h1>
      {!username ? (
        <Register onRegister={setUsername} />
      ) : (
        <>
          <ModuleList />
          <Progress username={username} />
        </>
      )}
    </div>
  );
}

export default App;