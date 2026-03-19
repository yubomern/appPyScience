import { useEffect, useState } from "react";
import axios from "axios";

export default function Chat() {
  const [msgs, setMsgs] = useState<any[]>([]);
  const [text, setText] = useState("");

  const load = async () => {
    const res = await axios.get("http://localhost:5000/messages");
    setMsgs(res.data);
  };

  useEffect(() => { load(); }, []);

  const send = async () => {
    await axios.post("http://localhost:5000/messages", {
      user: "Ali",
      content: text
    });
    setText("");
    load();
  };

  return (
    <div>
      <h2>Chat</h2>

      <div>
        {msgs.map((m, i) => (
          <div key={i}>
            <b>{m.user}:</b> {m.content}
          </div>
        ))}
      </div>

      <input value={text} onChange={e => setText(e.target.value)} />
      <button onClick={send}>Send</button>
    </div>
  );
}