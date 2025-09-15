import React, { useState, useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { ScrollArea } from '@/components/ui/scroll-area';
import { 
  MessageCircle, 
  X, 
  Send, 
  Bot, 
  User, 
  Sparkles, 
  HelpCircle,
  Lightbulb,
  Code,
  FileText,
  Minimize2,
  Maximize2,
  RotateCcw,
  Mic,
  MicOff
} from 'lucide-react';

const HelpBot = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [isMinimized, setIsMinimized] = useState(false);
  const [messages, setMessages] = useState([
    {
      id: 1,
      type: 'bot',
      content: "Hi! I'm your Moddy😍. I can help you with:\n\n• Dashboard navigation and features\n• SDLC process explanations\n• Project management tips\n• Diagram interpretations\n• Development best practices\n\nWhat would you like to know?😉",
      timestamp: new Date(),
      suggestions: [
        "How to create a new project?",
        "Explain SDLC phases",
        "What are class diagrams?",
        "Project management tips"
      ]
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const [isListening, setIsListening] = useState(false);
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  // Predefined responses for common questions
  const botResponses = {
    'how to create a new project': {
      content: "To create a new project:\n\n1. Go to the 'Projects' tab\n2. Select a project category (AI, Web Development, etc.)\n3. Browse available project templates\n4. Click on a project to view details\n5. Use the 'Start Project' button to begin\n\nYou can also use the AI Project Generator to create custom projects based on your ideas!",
      suggestions: ["Show me project categories", "What's the AI Project Generator?", "SDLC timeline explained"]
    },
    'explain sdlc phases': {
      content: "The Software Development Life Cycle (SDLC) consists of 6 main phases:\n\n🔍 **Requirements Analysis** - Gather and analyze project needs\n🎨 **System Design** - Create architecture and technical specs\n⚙️ **Implementation** - Code development and integration\n🧪 **Testing** - Quality assurance and bug fixes\n🚀 **Deployment** - Production release and launch\n🔧 **Maintenance** - Ongoing support and updates\n\nEach phase has specific deliverables, activities, and tools. You can view detailed timelines in the SDLC tab!",
      suggestions: ["Show SDLC timeline", "What are deliverables?", "Testing best practices"]
    },
    'what are class diagrams': {
      content: "Class diagrams are UML diagrams that show:\n\n📦 **Classes** - Objects with attributes and methods\n🔗 **Relationships** - How classes connect (inheritance, association)\n📋 **Attributes** - Data fields in each class\n⚡ **Methods** - Functions/operations classes can perform\n\nThey're essential for:\n• Object-oriented design\n• System architecture planning\n• Code structure visualization\n• Team communication\n\nYou can create and edit interactive class diagrams in the Diagrams tab!",
      suggestions: ["Other diagram types", "How to edit diagrams?", "Database design tips"]
    },
    'project management tips': {
      content: "Here are key project management tips:\n\n📋 **Planning**\n• Break down tasks into manageable chunks\n• Set realistic timelines and milestones\n• Define clear requirements upfront\n\n👥 **Team Collaboration**\n• Regular communication and updates\n• Use version control (Git)\n• Document decisions and changes\n\n📊 **Monitoring**\n• Track progress against milestones\n• Identify and mitigate risks early\n• Adapt to changing requirements\n\n🎯 **Quality**\n• Code reviews and testing\n• Continuous integration/deployment\n• User feedback incorporation",
      suggestions: ["SDLC best practices", "Team collaboration tools", "Risk management"]
    },
    'default': {
      content: "I understand you're asking about software development! While I have knowledge about SDLC processes, project management, and development best practices, I'd be happy to help with:\n\n• Dashboard navigation and features\n• SDLC phase explanations\n• Diagram types and usage\n• Project planning strategies\n• Development methodologies\n\nCould you be more specific about what you'd like to know?",
      suggestions: ["Dashboard features", "SDLC phases", "Diagram types", "Project planning"]
    }
  };

  // Scroll to bottom when new messages arrive
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  // Focus input when chat opens
  useEffect(() => {
    if (isOpen && !isMinimized) {
      setTimeout(() => inputRef.current?.focus(), 100);
    }
  }, [isOpen, isMinimized]);

  // Handle message sending
  const handleSendMessage = async () => {
    if (!inputMessage.trim()) return;

    const userMessage = {
      id: Date.now(),
      type: 'user',
      content: inputMessage,
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setIsTyping(true);

    // Simulate API call delay
    await new Promise(resolve => setTimeout(resolve, 1500));

    // Find appropriate response
    const query = inputMessage.toLowerCase();
    let response = botResponses.default;

    for (const [key, value] of Object.entries(botResponses)) {
      if (key !== 'default' && query.includes(key)) {
        response = value;
        break;
      }
    }

    const botMessage = {
      id: Date.now() + 1,
      type: 'bot',
      content: response.content,
      timestamp: new Date(),
      suggestions: response.suggestions
    };

    setMessages(prev => [...prev, botMessage]);
    setIsTyping(false);
  };

  // Handle suggestion click
  const handleSuggestionClick = (suggestion) => {
    setInputMessage(suggestion);
    setTimeout(() => handleSendMessage(), 100);
  };

  // Handle voice input (mock)
  const handleVoiceInput = () => {
    setIsListening(!isListening);
    if (!isListening) {
      // Mock voice recognition
      setTimeout(() => {
        setInputMessage("How do I create a new project?");
        setIsListening(false);
      }, 2000);
    }
  };

  // Clear conversation
  const handleClearChat = () => {
    setMessages([messages[0]]); // Keep welcome message
  };

  // Handle key press
  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  return (
    <>
      {/* Floating Chat Button */}
      <AnimatePresence>
        {!isOpen && (
          <motion.div
            initial={{ scale: 0, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            exit={{ scale: 0, opacity: 0 }}
            className="fixed bottom-6 right-6 z-50"
          >
            <Button
              onClick={() => setIsOpen(true)}
              size="lg"
              className="rounded-full w-14 h-14 shadow-lg hover:shadow-xl transition-all duration-300 bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700"
            >
              <MessageCircle className="h-6 w-6" />
            </Button>
            
            {/* Notification Badge */}
            <motion.div
              animate={{ scale: [1, 1.2, 1] }}
              transition={{ duration: 2, repeat: Infinity }}
              className="absolute -top-1 -right-1 w-4 h-4 bg-red-500 rounded-full flex items-center justify-center"
            >
              <span className="text-xs text-white font-bold">!</span>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Chat Window */}
      <AnimatePresence>
        {isOpen && (
          <motion.div
            initial={{ opacity: 0, y: 100, scale: 0.8 }}
            animate={{ 
              opacity: 1, 
              y: 0, 
              scale: 1,
              height: isMinimized ? 60 : 500 
            }}
            exit={{ opacity: 0, y: 100, scale: 0.8 }}
            transition={{ duration: 0.3, type: "spring", stiffness: 300 }}
            className="fixed bottom-6 right-6 w-96 z-50"
          >
            <Card className="shadow-2xl border-2 border-primary/20 bg-background/95 backdrop-blur-sm">
              {/* Header */}
              <CardHeader className="pb-3 cursor-pointer" onClick={() => setIsMinimized(!isMinimized)}>
                <div className="flex items-center justify-between">
                  <div className="flex items-center space-x-3">
                    <div className="relative">
                      <div className="w-10 h-10 bg-gradient-to-r from-blue-500 to-purple-600 rounded-full flex items-center justify-center">
                        <Bot className="h-5 w-5 text-white" />
                      </div>
                      <div className="absolute -bottom-1 -right-1 w-4 h-4 bg-green-500 rounded-full border-2 border-background"></div>
                    </div>
                    <div>
                      <CardTitle className="text-lg">Moddy Assistant</CardTitle>
                      <CardDescription className="text-xs">
                        {isTyping ? 'Typing...' : 'Online • Ready to help'}
                      </CardDescription>
                    </div>
                  </div>
                  
                  <div className="flex items-center space-x-1">
                    <Button
                      variant="ghost"
                      size="sm"
                      onClick={(e) => {
                        e.stopPropagation();
                        setIsMinimized(!isMinimized);
                      }}
                    >
                      {isMinimized ? <Maximize2 className="h-4 w-4" /> : <Minimize2 className="h-4 w-4" />}
                    </Button>
                    <Button
                      variant="ghost"
                      size="sm"
                      onClick={(e) => {
                        e.stopPropagation();
                        setIsOpen(false);
                      }}
                    >
                      <X className="h-4 w-4" />
                    </Button>
                  </div>
                </div>
              </CardHeader>

              {/* Chat Content */}
              <AnimatePresence>
                {!isMinimized && (
                  <motion.div
                    initial={{ opacity: 0, height: 0 }}
                    animate={{ opacity: 1, height: 'auto' }}
                    exit={{ opacity: 0, height: 0 }}
                    transition={{ duration: 0.2 }}
                  >
                    <CardContent className="p-0">
                      {/* Messages */}
                      <ScrollArea className="h-80 p-4">
                        <div className="space-y-4">
                          {messages.map((message) => (
                            <motion.div
                              key={message.id}
                              initial={{ opacity: 0, y: 10 }}
                              animate={{ opacity: 1, y: 0 }}
                              transition={{ duration: 0.3 }}
                              className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}
                            >
                              <div className={`flex items-start space-x-2 max-w-[80%] ${
                                message.type === 'user' ? 'flex-row-reverse space-x-reverse' : ''
                              }`}>
                                {/* Avatar */}
                                <div className={`w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0 ${
                                  message.type === 'user' 
                                    ? 'bg-primary' 
                                    : 'bg-gradient-to-r from-blue-500 to-purple-600'
                                }`}>
                                  {message.type === 'user' ? (
                                    <User className="h-4 w-4 text-white" />
                                  ) : (
                                    <Bot className="h-4 w-4 text-white" />
                                  )}
                                </div>
                                
                                {/* Message Content */}
                                <div className={`rounded-lg p-3 ${
                                  message.type === 'user'
                                    ? 'bg-primary text-primary-foreground'
                                    : 'bg-muted'
                                }`}>
                                  <div className="text-sm whitespace-pre-line">
                                    {message.content}
                                  </div>
                                  <div className="text-xs opacity-70 mt-1">
                                    {message.timestamp.toLocaleTimeString([], { 
                                      hour: '2-digit', 
                                      minute: '2-digit' 
                                    })}
                                  </div>
                                </div>
                              </div>
                            </motion.div>
                          ))}
                          
                          {/* Typing Indicator */}
                          {isTyping && (
                            <motion.div
                              initial={{ opacity: 0, y: 10 }}
                              animate={{ opacity: 1, y: 0 }}
                              className="flex justify-start"
                            >
                              <div className="flex items-start space-x-2">
                                <div className="w-8 h-8 bg-gradient-to-r from-blue-500 to-purple-600 rounded-full flex items-center justify-center">
                                  <Bot className="h-4 w-4 text-white" />
                                </div>
                                <div className="bg-muted rounded-lg p-3">
                                  <div className="flex space-x-1">
                                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
                                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                                  </div>
                                </div>
                              </div>
                            </motion.div>
                          )}
                          
                          {/* Suggestions */}
                          {messages.length > 0 && messages[messages.length - 1].suggestions && !isTyping && (
                            <motion.div
                              initial={{ opacity: 0, y: 10 }}
                              animate={{ opacity: 1, y: 0 }}
                              className="flex flex-wrap gap-2 mt-2"
                            >
                              {messages[messages.length - 1].suggestions.map((suggestion, index) => (
                                <Button
                                  key={index}
                                  variant="outline"
                                  size="sm"
                                  className="text-xs h-auto py-1 px-2"
                                  onClick={() => handleSuggestionClick(suggestion)}
                                >
                                  {suggestion}
                                </Button>
                              ))}
                            </motion.div>
                          )}
                        </div>
                        <div ref={messagesEndRef} />
                      </ScrollArea>

                      {/* Input Area */}
                      <div className="p-4 border-t border-border">
                        <div className="flex items-center space-x-2">
                          <div className="flex-1 relative">
                            <Input
                              ref={inputRef}
                              placeholder="Ask me anything about SDLC..."
                              value={inputMessage}
                              onChange={(e) => setInputMessage(e.target.value)}
                              onKeyPress={handleKeyPress}
                              className="pr-20"
                            />
                            <div className="absolute right-2 top-1/2 transform -translate-y-1/2 flex items-center space-x-1">
                              <Button
                                variant="ghost"
                                size="sm"
                                onClick={handleVoiceInput}
                                className={`h-6 w-6 p-0 ${isListening ? 'text-red-500' : 'text-muted-foreground'}`}
                              >
                                {isListening ? <MicOff className="h-3 w-3" /> : <Mic className="h-3 w-3" />}
                              </Button>
                              <Button
                                variant="ghost"
                                size="sm"
                                onClick={handleClearChat}
                                className="h-6 w-6 p-0 text-muted-foreground"
                              >
                                <RotateCcw className="h-3 w-3" />
                              </Button>
                            </div>
                          </div>
                          <Button
                            onClick={handleSendMessage}
                            disabled={!inputMessage.trim() || isTyping}
                            size="sm"
                          >
                            <Send className="h-4 w-4" />
                          </Button>
                        </div>
                        
                        {/* Quick Actions */}
                        <div className="flex items-center justify-between mt-2 text-xs text-muted-foreground">
                          <div className="flex items-center space-x-3">
                            <span className="flex items-center space-x-1">
                              <Sparkles className="h-3 w-3" />
                              <span>AI Powered</span>
                            </span>
                            <span className="flex items-center space-x-1">
                              <HelpCircle className="h-3 w-3" />
                              <span>24/7 Support</span>
                            </span>
                          </div>
                          <Badge variant="secondary" className="text-xs">
                            Beta
                          </Badge>
                        </div>
                      </div>
                    </CardContent>
                  </motion.div>
                )}
              </AnimatePresence>
            </Card>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
};

export default HelpBot;

