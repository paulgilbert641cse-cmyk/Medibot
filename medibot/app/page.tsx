"use client";

import type React from "react";

import { useState, useRef, useEffect } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card } from "@/components/ui/card";
import {
  Heart,
  Menu,
  Mic,
  Send,
  Pill,
  Stethoscope,
  Activity,
  Plus,
  MessageSquare,
  X,
} from "lucide-react";

interface Message {
  id: string;
  content: string;
  isUser: boolean;
  timestamp: Date;
}

interface ChatHistory {
  id: string;
  title: string;
  lastMessage: string;
  timestamp: Date;
  messages: Message[];
}

const quickOptions = [
  { id: "cough", label: "Cough", icon: "🫁" },
  { id: "stomach", label: "Stomach ache", icon: "🤢" },
  { id: "headache", label: "Headache", icon: "🤕" },
  { id: "fever", label: "Fever", icon: "🌡️" },
];

// Terms to highlight in bot replies (case-insensitive). Add more as needed.
const IMPORTANT_TERMS = [
  "paracetamol",
  "acetaminophen",
  "ibuprofen",
  "fever",
  "nausea",
  "vomiting",
  "rash",
  "difficulty breathing",
  "shortness of breath",
  "dengue",
  "migraine",
  "urgent",
  "emergency",
  "allergies",
  "severity",
  "onset",
  "consult",
  "seek urgent medical attention",
];

function escapeRegExp(s: string) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function renderWithBold(text: string) {
  if (!text) return null;
  // build regex from terms (longer terms first to match multi-word)
  const terms = IMPORTANT_TERMS.slice()
    .sort((a, b) => b.length - a.length)
    .map(escapeRegExp);
  const re = new RegExp(`(${terms.join("|")})`, "gi");
  const parts = text.split(re);
  return parts.map((part, i) => {
    if (part.match(re)) {
      return (
        <strong key={i} className="font-semibold">
          {part}
        </strong>
      );
    }
    return <span key={i}>{part}</span>;
  });
}

export default function MediBot() {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [currentChatId, setCurrentChatId] = useState("1");
  const [chatHistories, setChatHistories] = useState<ChatHistory[]>([
    {
      id: "1",
      title: "New Chat",
      lastMessage: "Hello, I am your AI health assistant...",
      timestamp: new Date(),
      messages: [],
    },
  ]);

  const [messages, setMessages] = useState<Message[]>([]);
  const [inputValue, setInputValue] = useState("");
  const [isTyping, setIsTyping] = useState(false);
  const [lastQuestion, setLastQuestion] = useState<string | null>(null);
  const [collected, setCollected] = useState<Record<string, string>>({});
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  const isOnsetMention = (text: string) => {
    if (!text) return false;
    const re =
      /\b(\d+\s*(?:days?|day|hours?|hour|weeks?|week)|yesterday|today|last night|ago)\b/i;
    return re.test(text);
  };

  const isMedicationRequest = (text: string) => {
    if (!text) return false;
    const medsRe =
      /\b(give me|medicine|meds|pill|tablet|paracetamol|ibuprofen|antibiotic|antibiotics)\b/i;
    return medsRe.test(text);
  };

  const isRedFlag = (collectedState: Record<string, string>) => {
    // Very simple heuristic: severe rating >=9 or mention of difficulty breathing
    const sev = parseInt(collectedState.severity || "0", 10);
    if (!isNaN(sev) && sev >= 9) return true;
    const other = (collectedState.other || "").toLowerCase();
    if (
      /difficulty breathing|shortness of breath|chest pain|unconscious|faint/i.test(
        other
      )
    )
      return true;
    return false;
  };

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const createNewChat = () => {
    const newChatId = Date.now().toString();
    const newChat: ChatHistory = {
      id: newChatId,
      title: "New Chat",
      lastMessage: "Start a new conversation...",
      timestamp: new Date(),
      messages: [],
    };
    setChatHistories((prev) => [newChat, ...prev]);
    setCurrentChatId(newChatId);
    setMessages([]);
    setSidebarOpen(false);
  };

  const switchToChat = (chatId: string) => {
    const chat = chatHistories.find((c) => c.id === chatId);
    if (chat) {
      setCurrentChatId(chatId);
      setMessages(chat.messages);
      setSidebarOpen(false);
    }
  };

  const handleSendMessage = async (content: string) => {
    if (!content.trim()) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      content: content.trim(),
      isUser: true,
      timestamp: new Date(),
    };

    const updatedMessages = [...messages, userMessage];
    setMessages(updatedMessages);
    setInputValue("");
    setIsTyping(true);

    setChatHistories((prev) =>
      prev.map((chat) => {
        if (chat.id === currentChatId) {
          return {
            ...chat,
            title:
              chat.title === "New Chat"
                ? content.slice(0, 30) + "..."
                : chat.title,
            lastMessage: content,
            timestamp: new Date(),
            messages: updatedMessages,
          };
        }
        return chat;
      })
    );

    // Call backend diagnosis API for non-medication flows and include matches in replies
    try {
      let botText = "";
      let nextQuestion: string | null = null;

      // medication branch handled locally without diagnosis fetch
      if (
        isMedicationRequest(content) &&
        lastQuestion !== "med_allergies" &&
        lastQuestion !== "med_other"
      ) {
        setCollected((prev) => ({ ...prev, med_request: content }));
        botText = `I can provide general advice about over-the-counter options, but first: do you have any allergies or are you taking other medications?`;
        nextQuestion = "med_allergies";
      } else if (lastQuestion === "med_allergies") {
        setCollected((prev) => ({ ...prev, med_allergies: content }));
        botText = `Thanks. Are you currently on any other medications or have chronic conditions (yes/no)?`;
        nextQuestion = "med_other";
      } else if (lastQuestion === "med_other") {
        setCollected((prev) => ({ ...prev, med_other: content }));
        if (isRedFlag({ ...collected, med_other: content })) {
          botText = `Based on what you've said, there are some concerning signs — please seek urgent medical attention or emergency care.`;
        } else {
          botText = `For general relief, common options include paracetamol (acetaminophen) or ibuprofen for fever and pain, following the dosing on the package for your age/weight. Avoid mixing multiple fever medicines. If you have allergies, chronic conditions, or take other meds, consult a clinician first. Would you like guidance on dosing or to find nearby medical care?`;
        }
        nextQuestion = null;
      } else {
        // For other dialog states, try to get diagnosis matches to display
        // Ask or store onset/other/severity as before
        if (lastQuestion === "onset") {
          setCollected((prev) => ({ ...prev, onset: content }));
          botText = `Thanks — noted that symptoms started ${content}. Do you have any other symptoms such as nausea, vomiting, rash, or difficulty breathing?`;
          nextQuestion = "other_symptoms";
        } else if (lastQuestion === "other_symptoms") {
          setCollected((prev) => ({ ...prev, other: content }));
          botText = `Understood. On a scale of 1-10, how severe would you rate your symptoms?`;
          nextQuestion = "severity";
        } else if (lastQuestion === "severity") {
          setCollected((prev) => ({ ...prev, severity: content }));
          botText = `Thanks for the details. Here's a short summary:\n- Symptoms: ${
            collected.onset ? collected.onset : "(onset: unknown)"
          }; ${
            collected.other
              ? collected.other
              : "(other symptoms: none reported)"
          }\n- Severity: ${content}\. I recommend seeing a healthcare professional for an in-person evaluation. Would you like tips for next steps?`;
          nextQuestion = null;
          setCollected({});
        } else {
          if (isOnsetMention(content)) {
            setCollected((prev) => ({ ...prev, onset: content }));
            botText = `Thanks — noted the onset as ${content}. Do you have any other symptoms such as nausea, vomiting, rash, or difficulty breathing?`;
            nextQuestion = "other_symptoms";
          } else {
            botText = `I understand you're experiencing ${content.toLowerCase()}. While I can provide general information, it's important to consult with a healthcare professional for proper diagnosis and treatment. When did these symptoms start?`;
            nextQuestion = "onset";
          }
        }

        // Call diagnose endpoint and append top matches if available
        try {
          const resp = await fetch("http://localhost:5000/api/diagnose", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text: content }),
          });
          const jd = await resp.json();
          const results = jd.results || [];
          if (Array.isArray(results) && results.length > 0) {
            const top = results
              .slice(0, 3)
              .map(
                (r: any) =>
                  `${r.disease} (${Math.round(
                    (r.confidence || r.score) * 100
                  )}%)`
              )
              .join("; ");
            botText += `\n\nTop matches: ${top}`;
          }
        } catch (e) {
          // ignore diagnose failures; still proceed with dialog
        }
      }

      const botMessage: Message = {
        id: (Date.now() + 1).toString(),
        content: botText,
        isUser: false,
        timestamp: new Date(),
      };

      const finalMessages = [...updatedMessages, botMessage];
      setMessages(finalMessages);
      setIsTyping(false);
      setLastQuestion(nextQuestion);

      setChatHistories((prev) =>
        prev.map((chat) => {
          if (chat.id === currentChatId) {
            return {
              ...chat,
              lastMessage: botMessage.content.slice(0, 50) + "...",
              timestamp: new Date(),
              messages: finalMessages,
            };
          }
          return chat;
        })
      );
    } catch (err) {
      // fallback: show a simple bot message on unexpected error
      const botMessage: Message = {
        id: (Date.now() + 1).toString(),
        content:
          "Sorry, I couldn't get suggestions right now. Please try again later.",
        isUser: false,
        timestamp: new Date(),
      };
      setMessages((m) => [...m, botMessage]);
      setIsTyping(false);
    }
  };

  const handleQuickOption = (option: (typeof quickOptions)[0]) => {
    handleSendMessage(option.label);
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    handleSendMessage(inputValue);
  };

  return (
    <div className="flex h-screen bg-background">
      <div
        className={`${
          sidebarOpen ? "translate-x-0" : "-translate-x-full"
        } fixed inset-y-0 left-0 z-50 w-80 bg-gradient-to-b from-medical-blue to-medical-blue/90 transition-transform duration-300 ease-in-out lg:translate-x-0 lg:static lg:inset-0`}
      >
        <div className="flex flex-col h-full">
          <div className="p-6 border-b border-white/20">
            <div className="flex items-center gap-3 mb-4">
              <div className="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center shadow-lg backdrop-blur-sm">
                <Stethoscope className="w-6 h-6 text-white" />
              </div>
              <div>
                <h1 className="text-2xl font-bold text-white">MediBot</h1>
                <p className="text-sm text-white/80">AI Health Assistant</p>
              </div>
            </div>

            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2 bg-white/20 px-3 py-1 rounded-full backdrop-blur-sm">
                <Activity className="w-4 h-4 text-white animate-pulse" />
                <span className="text-xs text-white font-medium">Online</span>
              </div>
              <Heart className="w-6 h-6 text-white hover:text-white/80 transition-colors cursor-pointer" />
            </div>
          </div>

          <div className="flex flex-col flex-1 p-4">
            <div className="flex items-center justify-between mb-4">
              <h2 className="text-white font-semibold">Chat History</h2>
              <Button
                onClick={() => setSidebarOpen(false)}
                variant="ghost"
                size="icon"
                className="text-white hover:bg-white/10 lg:hidden"
              >
                <X className="w-5 h-5" />
              </Button>
            </div>

            <Button
              onClick={createNewChat}
              className="w-full mb-4 bg-white/20 hover:bg-white/30 text-white rounded-lg backdrop-blur-sm border border-white/20"
            >
              <Plus className="w-4 h-4 mr-2" />
              New Chat
            </Button>

            {/* Chat History List */}
            <div className="flex-1 overflow-y-auto space-y-2">
              {chatHistories.map((chat) => (
                <div
                  key={chat.id}
                  onClick={() => switchToChat(chat.id)}
                  className={`p-3 rounded-lg cursor-pointer transition-all duration-200 hover:bg-white/10 ${
                    currentChatId === chat.id
                      ? "bg-white/20 border border-white/30"
                      : ""
                  }`}
                >
                  <div className="flex items-start gap-2">
                    <MessageSquare className="w-4 h-4 text-white mt-1 flex-shrink-0" />
                    <div className="flex-1 min-w-0">
                      <h3 className="text-white text-lg font-medium truncate">
                        {chat.title}
                      </h3>
                      <p className="text-white/70 text-base truncate mt-1">
                        {chat.lastMessage}
                      </p>
                      <p className="text-white/50 text-xs mt-1">
                        {chat.timestamp.getFullYear()}-
                        {String(chat.timestamp.getMonth() + 1).padStart(2, "0")}
                        -{String(chat.timestamp.getDate()).padStart(2, "0")}
                      </p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>

      {sidebarOpen && (
        <div
          className="fixed inset-0 bg-black/50 z-40 lg:hidden"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      <div className="flex flex-col flex-1 lg:ml-0">
        <header className="bg-white border-b border-gray-200 px-4 py-3 flex items-center lg:hidden">
          <Button
            onClick={() => setSidebarOpen(true)}
            variant="ghost"
            size="icon"
            className="text-medical-blue hover:bg-medical-blue/10"
          >
            <Menu className="w-6 h-6" />
          </Button>
        </header>

        <div className="flex-1 overflow-y-auto">
          {messages.length === 0 ? (
            <div className="flex flex-col items-center justify-center h-full px-6 text-center">
              <div className="w-20 h-20 bg-gradient-to-br from-medical-blue to-medical-blue/80 rounded-full flex items-center justify-center mb-6 shadow-xl">
                <Stethoscope className="w-10 h-10 text-white" />
              </div>

              <h1 className="text-4xl font-bold text-gray-900 mb-4">
                Hello, I'm <span className="text-medical-blue">MediBot</span>
              </h1>

              <p className="text-xl text-gray-600 mb-8 max-w-2xl leading-relaxed">
                Your AI health assistant. I'm here to help you understand your
                symptoms and provide general health information. How can I
                assist you today?
              </p>

              <div className="grid grid-cols-2 md:grid-cols-4 gap-4 max-w-4xl w-full">
                {quickOptions.map((option) => (
                  <Button
                    key={option.id}
                    variant="outline"
                    onClick={() => handleQuickOption(option)}
                    className="h-20 flex flex-col items-center gap-2 bg-white hover:bg-medical-blue/5 border-2 border-medical-blue/20 hover:border-medical-blue/40 rounded-xl transition-all duration-200 hover:scale-105"
                  >
                    <span className="text-2xl">{option.icon}</span>
                    <span className="text-sm font-medium text-gray-700">
                      {option.label}
                    </span>
                  </Button>
                ))}
              </div>
            </div>
          ) : (
            <div className="px-4 py-6 space-y-4">
              {messages.map((message) => (
                <div
                  key={message.id}
                  className={`flex ${
                    message.isUser ? "justify-end" : "justify-start"
                  }`}
                >
                  <div
                    className={`flex items-start gap-3 max-w-[80%] ${
                      message.isUser ? "flex-row-reverse" : "flex-row"
                    }`}
                  >
                    {!message.isUser && (
                      <div className="w-10 h-10 bg-gradient-to-br from-medical-blue to-medical-blue/80 rounded-full flex items-center justify-center flex-shrink-0 mt-1 shadow-lg border-2 border-white">
                        <Pill className="w-5 h-5 text-white" />
                      </div>
                    )}
                    {message.isUser && (
                      <div className="w-10 h-10 bg-gradient-to-br from-medical-blue to-medical-blue/60 rounded-full flex items-center justify-center flex-shrink-0 mt-1 shadow-lg border-2 border-white">
                        <span className="text-white font-bold text-sm">U</span>
                      </div>
                    )}
                    <Card
                      className={`chat-card-large shadow-lg border-2 ${
                        message.isUser
                          ? "bg-gradient-to-br from-medical-blue to-medical-blue/90 text-white border-medical-blue/30"
                          : "bg-white border-gray-200"
                      }`}
                    >
                      <p className="text-lg leading-relaxed">
                        {message.isUser
                          ? message.content
                          : renderWithBold(message.content)}
                      </p>
                      <p
                        className={`text-sm mt-2 ${
                          message.isUser ? "text-white/70" : "text-gray-500"
                        }`}
                      >
                        {String(message.timestamp.getHours()).padStart(2, "0")}:
                        {String(message.timestamp.getMinutes()).padStart(
                          2,
                          "0"
                        )}
                      </p>
                    </Card>
                  </div>
                </div>
              ))}

              {/* Typing Indicator */}
              {isTyping && (
                <div className="flex justify-start">
                  <div className="flex items-start gap-3 max-w-[80%]">
                    <div className="w-10 h-10 bg-gradient-to-br from-medical-blue to-medical-blue/80 rounded-full flex items-center justify-center flex-shrink-0 mt-1 shadow-lg border-2 border-white animate-pulse">
                      <Pill className="w-5 h-5 text-white" />
                    </div>
                    <Card className="bg-white border-2 border-gray-200 shadow-lg p-4">
                      <div className="flex gap-1">
                        <div
                          className="w-2 h-2 bg-medical-blue rounded-full animate-bounce"
                          style={{ animationDelay: "0ms" }}
                        />
                        <div
                          className="w-2 h-2 bg-medical-blue/80 rounded-full animate-bounce"
                          style={{ animationDelay: "150ms" }}
                        />
                        <div
                          className="w-2 h-2 bg-medical-blue/60 rounded-full animate-bounce"
                          style={{ animationDelay: "300ms" }}
                        />
                      </div>
                    </Card>
                  </div>
                </div>
              )}

              <div ref={messagesEndRef} />
            </div>
          )}
        </div>

        <div className="border-t border-gray-200 bg-white p-4">
          <form
            onSubmit={handleSubmit}
            className="flex items-center gap-3 max-w-4xl mx-auto"
          >
            <Button
              type="button"
              variant="ghost"
              size="icon"
              className="text-medical-blue hover:text-medical-blue/80 hover:bg-medical-blue/10 rounded-full"
            >
              <Mic className="w-5 h-5" />
            </Button>

            <div className="flex-1">
              <Input
                ref={inputRef}
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                placeholder="Describe your symptoms..."
                className="bg-gray-50 border border-gray-300 focus:ring-2 focus:ring-medical-blue focus:border-medical-blue h-12 ui-large-input"
              />
            </div>

            <Button
              type="submit"
              size="icon"
              disabled={!inputValue.trim() || isTyping}
              className="bg-medical-blue hover:bg-medical-blue/90 text-white shadow-lg transition-all duration-200 hover:scale-105 disabled:opacity-50 disabled:hover:scale-100 ui-large-button"
            >
              <Send className="w-5 h-5" />
            </Button>
          </form>

          <p className="text-xs text-center mt-3 text-gray-500">
            ⚠️ Always consult with a healthcare professional for serious
            symptoms.
          </p>
        </div>
      </div>
    </div>
  );
}
