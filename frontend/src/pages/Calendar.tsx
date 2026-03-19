import { useEffect, useState } from "react";
import axios from "axios";

export default function Calendar() {
  const [tasks, setTasks] = useState<any[]>([]);

  useEffect(() => {
    axios.get("http://localhost:5000/tasks")
      .then(res => setTasks(res.data));
  }, []);

  return (
    <div>
      <h2>Calendar Tasks</h2>
      {tasks.map(t => (
        <div key={t.id}>
          {t.title} - {t.date}
        </div>
      ))}
    </div>
  );
}