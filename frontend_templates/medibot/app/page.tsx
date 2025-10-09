"use client"

import type React from "react"

import { useState, useRef, useEffect } from "react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Card } from "@/components/ui/card"
import { Heart, Menu, Mic, Send, Pill, Stethoscope, Activity, Plus, MessageSquare, X } from "lucide-react"

interface Message {
  id: string
  content: string
  isUser: boolean
  timestamp: Date
}

interface ChatHistory {
  id: string
  title: string
  lastMessage: string
  timestamp: Date
  messages: Message[]
}

const quickOptions = [
  { id: "cough", label: "Cough", icon: "🫁" },
  { id: "stomach", label: "Stomach ache", icon: "🤢" },
  { id: "headache", label: "Headache", icon: "🤕" },
  { id: "fever", label: "Fever", icon: "🌡️" },
]

export default function MediBot() {
  const [sidebarOpen, setSidebarOpen] = useState(false)
  const [currentChatId, setCurrentChatId] = useState("1")
  const [chatHistories, setChatHistories] = useState<ChatHistory[]>([
    {
      id: "1",
      title: "New Chat",
      lastMessage: "Hello, I am your AI health assistant...",
      timestamp: new Date(),
      messages: [],
    },
  ])

  const [messages, setMessages] = useState<Message[]>([])
  const [inputValue, setInputValue] = useState("")
  const [isTyping, setIsTyping] = useState(false)
  const messagesEndRef = useRef<HTMLDivElement>(null)
  const inputRef = useRef<HTMLInputElement>(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const createNewChat = () => {
    const newChatId = Date.now().toString()
    const newChat: ChatHistory = {
      id: newChatId,
      title: "New Chat",
      lastMessage: "Start a new conversation...",
      timestamp: new Date(),
      messages: [],
    }
    setChatHistories((prev) => [newChat, ...prev])
    setCurrentChatId(newChatId)
    setMessages([])
    setSidebarOpen(false)
  }

  const switchToChat = (chatId: string) => {
    const chat = chatHistories.find((c) => c.id === chatId)
    if (chat) {
      setCurrentChatId(chatId)
      setMessages(chat.messages)
      setSidebarOpen(false)
    }
  }

  const handleSendMessage = async (content: string) => {
    if (!content.trim()) return

    const userMessage: Message = {
      id: Date.now().toString(),
      content: content.trim(),
      isUser: true,
      timestamp: new Date(),
    }

    const updatedMessages = [...messages, userMessage]
    setMessages(updatedMessages)
    setInputValue("")
    setIsTyping(true)

    setChatHistories((prev) =>
      prev.map((chat) => {
        if (chat.id === currentChatId) {
          return {
            ...chat,
            title: chat.title === "New Chat" ? content.slice(0, 30) + "..." : chat.title,
            lastMessage: content,
            timestamp: new Date(),
            messages: updatedMessages,
          }
        }
        return chat
      }),
    )

    // Simulate AI response
    setTimeout(() => {
      const botMessage: Message = {
        id: (Date.now() + 1).toString(),
        content: `I understand you're experiencing ${content.toLowerCase()}. While I can provide general information, it's important to consult with a healthcare professional for proper diagnosis and treatment. Can you tell me more about when these symptoms started?`,
        isUser: false,
        timestamp: new Date(),
      }
      const finalMessages = [...updatedMessages, botMessage]
      setMessages(finalMessages)
      setIsTyping(false)

      setChatHistories((prev) =>
        prev.map((chat) => {
          if (chat.id === currentChatId) {
            return {
              ...chat,
              lastMessage: botMessage.content.slice(0, 50) + "...",
              timestamp: new Date(),
              messages: finalMessages,
            }
          }
          return chat
        }),
      )
    }, 1500)
  }

  const handleQuickOption = (option: (typeof quickOptions)[0]) => {
    handleSendMessage(option.label)
  }

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    handleSendMessage(inputValue)
  }

  return (
    <div className="flex h-screen bg-background">
      <div
        className={`${sidebarOpen ? "translate-x-0" : "-translate-x-full"} fixed inset-y-0 left-0 z-50 w-80 bg-gradient-to-b from-medical-blue to-medical-blue/90 transition-transform duration-300 ease-in-out lg:translate-x-0 lg:static lg:inset-0`}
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
                    currentChatId === chat.id ? "bg-white/20 border border-white/30" : ""
                  }`}
                >
                  <div className="flex items-start gap-2">
                    <MessageSquare className="w-4 h-4 text-white mt-1 flex-shrink-0" />
                    <div className="flex-1 min-w-0">
                      <h3 className="text-white text-sm font-medium truncate">{chat.title}</h3>
                      <p className="text-white/70 text-xs truncate mt-1">{chat.lastMessage}</p>
                      <p className="text-white/50 text-xs mt-1">{chat.timestamp.toLocaleDateString()}</p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>

      {sidebarOpen && (
        <div className="fixed inset-0 bg-black/50 z-40 lg:hidden" onClick={() => setSidebarOpen(false)} />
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
                Your AI health assistant. I'm here to help you understand your symptoms and provide general health
                information. How can I assist you today?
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
                    <span className="text-sm font-medium text-gray-700">{option.label}</span>
                  </Button>
                ))}
              </div>
            </div>
          ) : (
            <div className="px-4 py-6 space-y-4">
              {messages.map((message) => (
                <div key={message.id} className={`flex ${message.isUser ? "justify-end" : "justify-start"}`}>
                  <div
                    className={`flex items-start gap-3 max-w-[80%] ${message.isUser ? "flex-row-reverse" : "flex-row"}`}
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
                      className={`p-4 shadow-lg border-2 ${
                        message.isUser
                          ? "bg-gradient-to-br from-medical-blue to-medical-blue/90 text-white border-medical-blue/30"
                          : "bg-white border-gray-200"
                      }`}
                    >
                      <p className="text-sm leading-relaxed">{message.content}</p>
                      <p className={`text-xs mt-2 ${message.isUser ? "text-white/70" : "text-gray-500"}`}>
                        {message.timestamp.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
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
          <form onSubmit={handleSubmit} className="flex items-center gap-3 max-w-4xl mx-auto">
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
                className="bg-gray-50 border border-gray-300 rounded-full px-4 py-2 focus:ring-2 focus:ring-medical-blue focus:border-medical-blue h-10"
              />
            </div>

            <Button
              type="submit"
              size="icon"
              disabled={!inputValue.trim() || isTyping}
              className="bg-medical-blue hover:bg-medical-blue/90 text-white rounded-full shadow-lg transition-all duration-200 hover:scale-105 disabled:opacity-50 disabled:hover:scale-100"
            >
              <Send className="w-4 h-4" />
            </Button>
          </form>

          <p className="text-xs text-center mt-3 text-gray-500">
            ⚠️ Always consult with a healthcare professional for serious symptoms.
          </p>
        </div>
      </div>
    </div>
  )
}
