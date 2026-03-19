import { useEffect, useState } from "react";
import axios from "axios";

type Task = {
  id: number;
  title: string;
  status: string;
};

export default function Kanban() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [title, setTitle] = useState("");

  const load = async () => {
    const res = await axios.get("http://localhost:5000/tasks");
    setTasks(res.data);
  };

  useEffect(() => { load(); }, []);

  const addTask = async () => {
    await axios.post("http://localhost:5000/tasks", {
      title,
      status: "TODO"
    });
    load();
  };

  const move = async (id: number, status: string) => {
    await axios.put(`http://localhost:5000/tasks/${id}`, { status });
    load();
  };

  return (
    <div>
      <h2>Kanban</h2>

      <input value={title} onChange={e => setTitle(e.target.value)} />
      <button onClick={addTask}>Add</button>

      {["TODO", "DOING", "DONE"].map(col => (
        <div key={col}>
          <h3>{col}</h3>
          {tasks.filter(t => t.status === col).map(t => (
            <div key={t.id}>
              {t.title}
              {col !== "DONE" && (
                <button onClick={() => move(t.id, col === "TODO" ? "DOING" : "DONE")}>
                  →
                </button>
              )}
            </div>
          ))}
        </div>
      ))}
    </div>
  );
}