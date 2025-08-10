import React, { useEffect, useState } from "react";

function Progress({ username }) {
  const [progress, setProgress] = useState([]);

  useEffect(() => {
    fetch(`http://127.0.0.1:8000/progress/${username}`)
      .then(res => res.json())
      .then(data => setProgress(data.reports || []));
  }, [username]);

  return (
    <div>
      <h2>Your Progress</h2>
      <ul>
        {progress.map((report, idx) => (
          <li key={idx}>{report}</li>
        ))}
      </ul>
    </div>
  );
}

export default Progress;