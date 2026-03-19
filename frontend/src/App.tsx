import { BrowserRouter, Routes, Route } from "react-router-dom";
import Kanban from "./pages/Kanban";
import Calendar from "./pages/Calendar";
import Chat from "./pages/Chat";

function App() {
  return (
    <BrowserRouter>
      <nav>
        <a href="/">Kanban</a> | 
        <a href="/calendar">Calendar</a> | 
        <a href="/chat">Chat</a>
      </nav>

      <Routes>
        <Route path="/" element={<Kanban />} />
        <Route path="/calendar" element={<Calendar />} />
        <Route path="/chat" element={<Chat />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;