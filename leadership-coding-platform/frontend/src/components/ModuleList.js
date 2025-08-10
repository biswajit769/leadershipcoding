import React, { useEffect, useState } from "react";

function ModuleList() {
  const [modules, setModules] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/modules")
      .then(res => res.json())
      .then(setModules);
  }, []);

  return (
    <div>
      <h2>Available Modules</h2>
      <ul>
        {modules.map(m => (
          <li key={m.id}>
            <strong>{m.title}</strong>: {m.description}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default ModuleList;