import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Send, Mic, Settings, MessageSquare, Plus, 
  Trash2, Monitor, Cpu, Battery, Info, 
  Menu, X, Image as ImageIcon 
} from 'lucide-react';
import axios from 'axios';

const API_BASE = "http://localhost:8000";

const App = () => {
  const [messages, setMessages] = useState([
    { sender: "Nova", text: "Hello! I'm Nova. How can I help you today?", id: 0 }
  ]);
  const [inputText, setInputText] = useState("");
  const [isListening, setIsListening] = useState(false);
  const [isSidebarOpen, setIsSidebarOpen] = useState(true);
  const [status, setStatus] = useState("Online");
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(scrollToBottom, [messages]);

  const handleSend = async () => {
    if (!inputText.trim()) return;

    const userMsg = { sender: "User", text: inputText, id: Date.now() };
    setMessages(prev => [...prev, userMsg]);
    setInputText("");

    try {
      const response = await axios.post(`${API_BASE}/chat`, { text: inputText });
      const novaMsg = { sender: "Nova", text: response.data.text, id: Date.now() + 1 };
      setMessages(prev => [...prev, novaMsg]);
    } catch (error) {
      console.error("Error communicating with Nova:", error);
      setMessages(prev => [...prev, { sender: "Nova", text: "Sorry, I'm having trouble connecting to the backend.", id: Date.now() + 1 }]);
    }
  };

  const handleVoiceToggle = () => {
    // For this version, we'll just trigger the backend voice engine status or a dummy listener
    // In a full implementation, you could use the Web Speech API here
    setIsListening(!isListening);
    if (!isListening) {
      // Trigger voice command on backend
      axios.post(`${API_BASE}/chat`, { text: "hey nova" });
    }
  };

  return (
    <div className="flex h-screen bg-background text-white font-inter">
      {/* Sidebar */}
      <AnimatePresence>
        {isSidebarOpen && (
          <motion.aside 
            initial={{ x: -300 }}
            animate={{ x: 0 }}
            exit={{ x: -300 }}
            className="w-72 bg-sidebar flex flex-col border-r border-white/10 z-50"
          >
            <div className="p-4">
              <button 
                onClick={() => setMessages([{ sender: "Nova", text: "Hello! New chat started.", id: Date.now() }])}
                className="w-full flex items-center gap-3 px-4 py-3 border border-white/20 rounded-lg hover:bg-white/5 transition-colors"
              >
                <Plus size={18} />
                <span>New Chat</span>
              </button>
            </div>

            <div className="flex-1 overflow-y-auto p-4 space-y-2 scrollbar-hide">
              <div className="text-xs font-semibold text-white/40 uppercase tracking-wider mb-4">History</div>
              <div className="flex items-center gap-3 p-3 bg-white/5 rounded-lg border border-white/10 cursor-pointer">
                <MessageSquare size={16} className="text-accent" />
                <span className="truncate text-sm">Recent Conversation</span>
              </div>
            </div>

            <div className="p-4 border-t border-white/10">
              <button className="w-full flex items-center gap-3 p-3 hover:bg-white/5 rounded-lg transition-colors text-white/70 hover:text-white">
                <Settings size={18} />
                <span>Settings</span>
              </button>
            </div>
          </motion.aside>
        )}
      </AnimatePresence>

      {/* Main Content */}
      <main className="flex-1 flex flex-col relative overflow-hidden">
        {/* Header */}
        <header className="h-16 flex items-center justify-between px-6 border-b border-white/10 glass-morphism sticky top-0 z-40">
          <div className="flex items-center gap-4">
            <button onClick={() => setIsSidebarOpen(!isSidebarOpen)} className="hover:text-accent transition-colors">
              {isSidebarOpen ? <X size={24} /> : <Menu size={24} />}
            </button>
            <div className="flex items-center gap-2">
              <img src={`${API_BASE}/assets/nova_logo.png`} alt="Nova Logo" className="w-8 h-8 rounded-full" />
              <h1 className="font-orbitron text-xl font-bold text-accent tracking-widest">NOVA AI</h1>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <div className={`w-2 h-2 rounded-full ${status === "Online" ? "bg-green-500 shadow-[0_0_8px_rgba(34,197,94,0.6)]" : "bg-red-500"}`}></div>
            <span className="text-sm font-medium text-white/60">{status}</span>
          </div>
        </header>

        {/* Chat Area */}
        <div className="flex-1 overflow-y-auto p-6 md:p-12 space-y-8 scrollbar-hide">
          {messages.map((msg) => (
            <motion.div 
              key={msg.id}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className={`flex ${msg.sender === "User" ? "justify-end" : "justify-start"}`}
            >
              <div className={`max-w-2xl flex gap-4 ${msg.sender === "User" ? "flex-row-reverse" : "flex-row"}`}>
                <div className={`w-10 h-10 rounded-full flex items-center justify-center shrink-0 ${msg.sender === "User" ? "bg-accent/20 border border-accent/40" : "bg-purple-500/20 border border-purple-500/40"}`}>
                  {msg.sender === "User" ? "👤" : "✨"}
                </div>
                <div className={`p-4 rounded-2xl ${msg.sender === "User" ? "bg-accent/10 border border-accent/20 rounded-tr-none" : "bg-white/5 border border-white/10 rounded-tl-none"} shadow-xl`}>
                  <p className="text-white/90 leading-relaxed whitespace-pre-wrap">{msg.text}</p>
                </div>
              </div>
            </motion.div>
          ))}
          <div ref={messagesEndRef} />
        </div>

        {/* Input Area */}
        <div className="p-6 md:p-10 border-t border-white/10 glass-morphism">
          <div className="max-w-4xl mx-auto relative">
            <input 
              type="text" 
              value={inputText}
              onChange={(e) => setInputText(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSend()}
              placeholder="Message Nova..."
              className="w-full bg-sidebar border border-white/10 rounded-2xl py-4 pl-6 pr-24 focus:outline-none focus:border-accent/50 transition-all shadow-2xl"
            />
            <div className="absolute right-3 top-1/2 -translate-y-1/2 flex items-center gap-2">
              <button 
                onClick={handleVoiceToggle}
                className={`p-2.5 rounded-xl transition-all ${isListening ? "bg-red-500/20 text-red-500 shadow-[0_0_15px_rgba(239,68,68,0.4)]" : "hover:bg-white/5 text-white/50 hover:text-white"}`}
              >
                <Mic size={20} className={isListening ? "animate-pulse" : ""} />
              </button>
              <button 
                onClick={handleSend}
                className="p-2.5 bg-accent text-background rounded-xl hover:scale-105 active:scale-95 transition-all shadow-lg"
              >
                <Send size={20} />
              </button>
            </div>
          </div>
          <div className="text-center mt-4 text-xs text-white/30">
            Nova can execute system commands. Try "Take a screenshot" or "Check battery".
          </div>
        </div>
      </main>
    </div>
  );
};

export default App;
