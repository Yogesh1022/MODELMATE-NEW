import React, { useState, useRef, useEffect, useMemo, useCallback } from 'react';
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
      content: "Hi! I'm your Moddy😍. I'm trained on 60+ questions and can help you with:\n\n🔄 **SDLC & Development (25 topics)**\n• Software Development Life Cycle phases\n• Process models (Waterfall, Agile, Iterative)\n• Requirements analysis and verification\n• Feasibility studies and design principles\n\n📊 **UML & Diagrams (20 topics)**\n• All UML diagram types and usage\n• Class, Use Case, Sequence, Activity diagrams\n• Relationships, inheritance, and dependencies\n• Data flow diagrams and modeling\n\n🤖 **ModelMate Platform (15 topics)**\n• AI-powered diagram generation\n• Dataset management and embeddings\n• Prompt-based diagram creation\n• Workflow and advanced features\n\n⚡ **NEW: Slash Commands!**\nType `/help` to see all available commands\n\nWhat would you like to learn about?😉",
      timestamp: new Date(),
      suggestions: [
        "/help",
        "What is the full form of SDLC?", 
        "What is UML?",
        "What is ModelMate?"
      ]
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const [isListening, setIsListening] = useState(false);
  const [commandSuggestions, setCommandSuggestions] = useState([]);
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  // Predefined responses for common questions
  const botResponses = {
    // SDLC Fundamentals
    'what is the full form of sdlc': {
      content: "SDLC stands for **Software Development Life Cycle**.\n\nIt's a systematic process used by software development teams to design, develop, test, and deploy high-quality software applications. The SDLC provides a structured approach to software development that helps ensure projects are completed on time, within budget, and meet user requirements.",
      suggestions: ["Name the phases of the SDLC", "What is the waterfall model?", "How does Agile differ from Waterfall?"]
    },
    'name the phases of the sdlc': {
      content: "The SDLC consists of **6 main phases**:\n\n1. **📋 Requirements Analysis** - Gathering and documenting what the software should do\n2. **🎨 System Design** - Creating the architecture and technical specifications\n3. **⚙️ Implementation/Coding** - Writing the actual code\n4. **🧪 Testing** - Finding and fixing bugs, ensuring quality\n5. **🚀 Deployment** - Releasing the software to users\n6. **🔧 Maintenance** - Ongoing support, updates, and enhancements\n\nEach phase has specific deliverables and activities that guide the development process.",
      suggestions: ["What is the purpose of the requirement analysis phase?", "Define verification and validation", "What is the iterative model in SDLC?"]
    },
    'what is the purpose of the requirement analysis phase': {
      content: "The **Requirements Analysis Phase** serves several critical purposes:\n\n🎯 **Primary Goals:**\n• Understand what stakeholders need from the software\n• Document functional and non-functional requirements\n• Identify constraints, assumptions, and dependencies\n• Establish project scope and boundaries\n\n📋 **Key Activities:**\n• Stakeholder interviews and surveys\n• Business process analysis\n• Requirements documentation\n• Feasibility assessment\n• Risk identification\n\n✅ **Deliverables:**\n• Requirements specification document\n• Use cases and user stories\n• Acceptance criteria\n• Project scope statement",
      suggestions: ["Explain the difference between functional and non-functional requirements", "What is the waterfall model?", "Define verification and validation"]
    },
    'explain the difference between functional and non-functional requirements': {
      content: "**Functional Requirements** define WHAT the system should do:\n\n✅ **Examples:**\n• User login and authentication\n• Data processing and calculations\n• Report generation\n• Email notifications\n• Search functionality\n\n**Non-Functional Requirements** define HOW the system should perform:\n\n⚡ **Examples:**\n• **Performance** - Response time < 2 seconds\n• **Security** - Data encryption, access control\n• **Scalability** - Handle 10,000 concurrent users\n• **Usability** - Easy to learn interface\n• **Reliability** - 99.9% uptime\n• **Compatibility** - Works on different browsers",
      suggestions: ["What is the purpose of the requirement analysis phase?", "What is the waterfall model?", "How does Agile differ from Waterfall?"]
    },
    'what is the waterfall model': {
      content: "The **Waterfall Model** is a linear, sequential SDLC approach:\n\n🌊 **Characteristics:**\n• Each phase must be completed before the next begins\n• No overlapping phases\n• Heavy documentation\n• Changes are difficult once a phase is complete\n\n📋 **Phase Sequence:**\n1. Requirements → 2. Design → 3. Implementation → 4. Testing → 5. Deployment → 6. Maintenance\n\n✅ **When to Use:**\n• Well-defined, stable requirements\n• Simple, small projects\n• Experienced development teams\n• Regulated industries (healthcare, aerospace)\n• Fixed budget and timeline projects",
      suggestions: ["How does Agile differ from Waterfall?", "What is the iterative model in SDLC?", "Name the phases of the SDLC"]
    },
    'how does the agile model differ from the waterfall model': {
      content: "**Key Differences between Agile and Waterfall:**\n\n🌊 **Waterfall:**\n• Linear, sequential phases\n• Heavy upfront planning\n• Documentation-driven\n• Changes are expensive\n• Testing at the end\n• Customer feedback late in process\n\n🔄 **Agile:**\n• Iterative, incremental development\n• Adaptive planning\n• Working software over documentation\n• Embraces change\n• Continuous testing\n• Regular customer collaboration\n\n⚡ **Agile Benefits:**\n• Faster delivery of working software\n• Better response to changing requirements\n• Improved customer satisfaction\n• Higher team collaboration\n• Reduced project risk",
      suggestions: ["What is the iterative model in SDLC?", "What is the waterfall model?", "Define verification and validation"]
    },
    'what is the iterative model in sdlc': {
      content: "The **Iterative Model** develops software through repeated cycles:\n\n🔄 **Key Concepts:**\n• Software is built incrementally\n• Each iteration produces a working version\n• Feedback is incorporated in next iteration\n• Gradual refinement and improvement\n\n📋 **Iteration Process:**\n1. **Planning** - Define scope for iteration\n2. **Analysis & Design** - Detailed planning\n3. **Implementation** - Code development\n4. **Testing** - Quality assurance\n5. **Review** - Stakeholder feedback\n\n✅ **Advantages:**\n• Early delivery of partial functionality\n• Reduced risk through regular feedback\n• Better change management\n• Continuous improvement\n• Lower initial investment",
      suggestions: ["How does Agile differ from Waterfall?", "What is the waterfall model?", "Define verification and validation"]
    },
    'define verification and validation': {
      content: "**Verification** and **Validation** are two crucial quality assurance processes:\n\n✅ **Verification** - \"Are we building the product right?\"\n• Checks if software meets specified requirements\n• Reviews, inspections, walkthroughs\n• Static testing methods\n• Document reviews, code reviews\n• Ensures compliance with standards\n\n🎯 **Validation** - \"Are we building the right product?\"\n• Checks if software meets user needs\n• Dynamic testing with actual execution\n• User acceptance testing\n• End-to-end testing\n• Confirms fitness for purpose\n\n**Simple Example:**\n• Verification: Code review to check login function\n• Validation: Testing login with real users",
      suggestions: ["What is the iterative model in SDLC?", "Name the phases of the SDLC", "How does Agile differ from Waterfall?"]
    },

    // UML & Diagrams
    'what is uml': {
      content: "**UML (Unified Modeling Language)** is a standardized visual language for software design:\n\n🎯 **Purpose:**\n• Visualize system design and architecture\n• Communicate complex ideas clearly\n• Document software systems\n• Bridge gap between analysis and implementation\n\n📊 **UML Diagram Categories:**\n\n**Structural Diagrams:**\n• Class Diagrams - System structure\n• Component Diagrams - System components\n• Deployment Diagrams - Hardware/software mapping\n\n**Behavioral Diagrams:**\n• Use Case Diagrams - System functionality\n• Sequence Diagrams - Interaction flows\n• Activity Diagrams - Process workflows\n• State Diagrams - State transitions",
      suggestions: ["What is a class diagram used for?", "What is a use case diagram?", "What is a sequence diagram?"]
    },
    'what is a use case diagram': {
      content: "A **Use Case Diagram** represents system functionality from user perspective:\n\n🎭 **Key Components:**\n• **Actors** - Users or external systems\n• **Use Cases** - System functions/features\n• **Relationships** - How actors interact with use cases\n• **System Boundary** - Scope of the system\n\n📋 **Purpose:**\n• Identify system requirements\n• Show who can do what\n• Define system scope\n• Communicate with stakeholders\n\n**Example - Online Shopping:**\n• **Actors:** Customer, Admin, Payment System\n• **Use Cases:** Login, Browse Products, Make Payment, Manage Inventory\n• **Relationships:** Customer can Login, Browse Products, Make Payment",
      suggestions: ["What is a class diagram used for?", "What is a sequence diagram?", "What is an activity diagram?"]
    },
    'what is a class diagram used for': {
      content: "**Class Diagrams** are used for object-oriented system design:\n\n🏗️ **Primary Uses:**\n• Model system structure and relationships\n• Define classes, attributes, and methods\n• Show inheritance and associations\n• Guide code implementation\n• Document system architecture\n\n📦 **Components:**\n• **Classes** - Blueprints for objects\n• **Attributes** - Data properties\n• **Methods** - Functions/operations\n• **Relationships** - How classes connect\n\n🔗 **Relationship Types:**\n• **Association** - General relationship\n• **Aggregation** - \"Has-a\" relationship\n• **Composition** - Strong \"part-of\" relationship\n• **Inheritance** - \"Is-a\" relationship\n• **Dependency** - One class uses another",
      suggestions: ["What is a use case diagram?", "What is a sequence diagram?", "What is UML?"]
    },
    'what is a sequence diagram': {
      content: "**Sequence Diagrams** show how objects interact over time:\n\n⏰ **Key Features:**\n• Shows object interactions chronologically\n• Displays message flow between objects\n• Represents method calls and responses\n• Illustrates system behavior for specific scenarios\n\n📋 **Components:**\n• **Lifelines** - Vertical lines representing objects\n• **Messages** - Horizontal arrows between lifelines\n• **Activation Boxes** - Show when object is active\n• **Return Messages** - Dashed arrows for responses\n\n🎯 **Uses:**\n• Design method interactions\n• Document complex workflows\n• Validate system behavior\n• Debug interaction problems\n• Communicate design decisions",
      suggestions: ["What is an activity diagram?", "What is a class diagram used for?", "What is UML?"]
    },
    'what is an activity diagram': {
      content: "**Activity Diagrams** model workflows and business processes:\n\n🔄 **Purpose:**\n• Show step-by-step activities\n• Model business processes\n• Represent parallel activities\n• Document decision points\n• Illustrate complex algorithms\n\n🎯 **Key Elements:**\n• **Start/End Nodes** - Beginning and completion\n• **Activities** - Tasks or operations\n• **Decision Nodes** - Branching points\n• **Fork/Join** - Parallel activities\n• **Swimlanes** - Responsibility divisions\n\n✅ **Common Uses:**\n• Business process modeling\n• Workflow documentation\n• System requirement analysis\n• User interface flow design\n• Algorithm representation",
      suggestions: ["What is a sequence diagram?", "What is a use case diagram?", "What is UML?"]
    },

    // ModelMate Concepts
    'what is modelmate': {
      content: "**ModelMate** is an AI-powered software development assistant that generates UML diagrams and provides SDLC guidance:\n\n🤖 **Core Features:**\n• **Prompt-based Diagram Generation** - Create diagrams from natural language\n• **Multi-diagram Support** - Class, Use Case, Sequence, Activity diagrams\n• **Dataset-driven** - Uses project knowledge base\n• **Interactive Interface** - Real-time diagram editing\n• **SDLC Guidance** - Process recommendations and best practices\n\n🎯 **Purpose:**\n• Accelerate software design process\n• Reduce manual diagram creation time\n• Ensure consistent modeling standards\n• Support learning and education\n• Bridge gap between ideas and implementation",
      suggestions: ["Explain the purpose of ModelMate", "What types of diagrams can ModelMate generate?", "What is a dataset in the context of ModelMate?"]
    },
    'explain the purpose of modelmate': {
      content: "**ModelMate's Primary Purposes:**\n\n🚀 **Accelerate Development:**\n• Generate diagrams 10x faster than manual creation\n• Reduce design iteration time\n• Automate repetitive modeling tasks\n\n📚 **Educational Support:**\n• Teach UML and SDLC concepts\n• Provide interactive learning experience\n• Offer real-time guidance and suggestions\n\n🎯 **Quality Improvement:**\n• Ensure consistent diagram standards\n• Reduce modeling errors\n• Enforce best practices\n\n🤝 **Team Collaboration:**\n• Standardize design communication\n• Share and reuse diagram templates\n• Maintain project knowledge base\n\n💡 **Innovation:**\n• AI-powered design assistance\n• Natural language to diagram conversion\n• Smart suggestions and recommendations",
      suggestions: ["What is ModelMate?", "What types of diagrams can ModelMate generate?", "Describe the complete end-to-end workflow of ModelMate"]
    },
    'what types of diagrams can modelmate generate': {
      content: "**ModelMate supports 4 main UML diagram types:**\n\n🏗️ **Class Diagrams:**\n• System structure and relationships\n• Object-oriented design\n• Code architecture planning\n\n👥 **Use Case Diagrams:**\n• System functionality overview\n• Actor-system interactions\n• Requirement visualization\n\n⏰ **Sequence Diagrams:**\n• Object interaction flows\n• Method call sequences\n• Time-based behavior\n\n🔄 **Activity Diagrams:**\n• Business process flows\n• Workflow modeling\n• Algorithm representation\n\n🎯 **Generation Methods:**\n• Natural language prompts\n• Project template selection\n• Dataset-based suggestions\n• Interactive editing and refinement",
      suggestions: ["Describe the complete end-to-end workflow of ModelMate", "What is ModelMate?", "What is a dataset in the context of ModelMate?"]
    },
    'what is a dataset in the context of modelmate': {
      content: "In **ModelMate**, a **Dataset** is a knowledge base of project information:\n\n📊 **Dataset Contents:**\n• **Project Descriptions** - Detailed project requirements\n• **Domain Categories** - AI, Web Dev, Mobile, etc.\n• **Diagram Templates** - Pre-built diagram structures\n• **Embeddings** - AI-searchable project representations\n• **Metadata** - Project tags, complexity, technologies\n\n🎯 **Purpose:**\n• Match user prompts to relevant projects\n• Provide context for diagram generation\n• Enable intelligent suggestions\n• Support domain-specific modeling\n• Maintain consistency across projects\n\n🔍 **How It Works:**\n1. User provides project description\n2. ModelMate searches dataset using embeddings\n3. Finds most relevant project matches\n4. Generates diagrams based on matched context",
      suggestions: ["What are embeddings?", "How does ModelMate check if a project exists in the dataset?", "What is ModelMate?"]
    },
    'what are embeddings': {
      content: "**Embeddings** are AI-generated numerical representations of text:\n\n🧠 **What They Are:**\n• Vector representations of words/sentences\n• Capture semantic meaning mathematically\n• Enable AI to understand text similarity\n• High-dimensional arrays of numbers\n\n🎯 **Purpose in ModelMate:**\n• **Semantic Search** - Find similar projects by meaning\n• **Context Matching** - Match user prompts to datasets\n• **Intelligent Suggestions** - Recommend relevant templates\n• **Quality Filtering** - Identify best project matches\n\n🔍 **How They Work:**\n1. Text is converted to numerical vectors\n2. Similar concepts have similar vector patterns\n3. AI can calculate similarity scores\n4. Most relevant matches are selected\n\n**Example:** \"E-commerce website\" and \"Online shopping platform\" would have similar embeddings despite different words.",
      suggestions: ["What is a dataset in the context of ModelMate?", "How does ModelMate check if a project exists in the dataset?", "What is ModelMate?"]
    },
    'how does modelmate check if a project exists in the dataset': {
      content: "**ModelMate uses a multi-step matching process:**\n\n🔍 **Step 1: Embedding Generation**\n• Convert user prompt to vector representation\n• Extract key concepts and requirements\n• Generate semantic fingerprint\n\n📊 **Step 2: Similarity Calculation**\n• Compare prompt embedding with dataset embeddings\n• Calculate similarity scores (0-1 range)\n• Rank projects by relevance\n\n🎯 **Step 3: Threshold Check**\n• Set minimum similarity threshold (e.g., 0.7)\n• Projects above threshold = \"Match Found\"\n• Projects below threshold = \"No Match\"\n\n✅ **Step 4: Result Processing**\n• **High Match (>0.8)** - Use existing project\n• **Medium Match (0.6-0.8)** - Suggest similar projects\n• **Low Match (<0.6)** - Create new project template\n\n🔧 **Fuzzy Matching** handles variations in wording while maintaining accuracy.",
      suggestions: ["What are embeddings?", "What is a dataset in the context of ModelMate?", "Describe the complete end-to-end workflow of ModelMate"]
    },

    // Advanced ModelMate Workflow
    'describe the complete end-to-end workflow of modelmate': {
      content: "**ModelMate's Complete Workflow:**\n\n🎯 **1. User Input Processing**\n• Receive natural language project description\n• Parse and extract key requirements\n• Identify requested diagram type\n• Validate input completeness\n\n🔍 **2. Dataset Search**\n• Generate embeddings from user prompt\n• Search existing project dataset\n• Calculate similarity scores\n• Rank potential matches\n\n🎨 **3. Diagram Generation**\n• **If Match Found:** Adapt existing template\n• **If No Match:** Create from scratch using AI\n• Apply domain-specific patterns\n• Generate initial diagram structure\n\n✨ **4. Rendering & Display**\n• Convert diagram data to visual format\n• Apply styling and layout rules\n• Enable interactive editing\n• Display to user\n\n💾 **5. Storage & Learning**\n• Save generated diagrams\n• Update user history\n• Optionally add to dataset\n• Improve future recommendations",
      suggestions: ["What types of diagrams can ModelMate generate?", "How does ModelMate check if a project exists in the dataset?", "What is ModelMate?"]
    },

    // Default responses for unmatched queries
    'how to create a new project': {
      content: "To create a new project:\n\n1. Go to the 'Projects' tab\n2. Select a project category (AI, Web Development, etc.)\n3. Browse available project templates\n4. Click on a project to view details\n5. Use the 'Start Project' button to begin\n\nYou can also use the AI Project Generator to create custom projects based on your ideas!",
      suggestions: ["What is ModelMate?", "What types of diagrams can ModelMate generate?", "Name the phases of the SDLC"]
    },
    'project management tips': {
      content: "Here are key project management tips:\n\n📋 **Planning**\n• Break down tasks into manageable chunks\n• Set realistic timelines and milestones\n• Define clear requirements upfront\n\n👥 **Team Collaboration**\n• Regular communication and updates\n• Use version control (Git)\n• Document decisions and changes\n\n📊 **Monitoring**\n• Track progress against milestones\n• Identify and mitigate risks early\n• Adapt to changing requirements\n\n🎯 **Quality**\n• Code reviews and testing\n• Continuous integration/deployment\n• User feedback incorporation",
      suggestions: ["Name the phases of the SDLC", "What is the waterfall model?", "How does Agile differ from Waterfall?"]
    },
    'default': {
      content: "I'm Moddy, your AI assistant specializing in:\n\n🔄 **SDLC & Development**\n• Software Development Life Cycle phases\n• Process models (Waterfall, Agile, Iterative)\n• Requirements analysis and design\n\n📊 **UML & Diagrams**\n• Class, Use Case, Sequence, Activity diagrams\n• UML relationships and notation\n• Diagram best practices\n\n🤖 **ModelMate Platform**\n• AI-powered diagram generation\n• Dataset and embedding concepts\n• Workflow and features\n\nWhat would you like to learn about?",
      suggestions: ["What is the full form of SDLC?", "What is UML?", "What is ModelMate?", "Name the phases of the SDLC"]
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

  // Clear conversation
  const handleClearChat = useCallback(() => {
    setMessages([messages[0]]); // Keep welcome message
  }, [messages]);

  // Command handlers
  const commands = useMemo(() => ({
    '/help': {
      description: 'Show available commands',
      handler: () => ({
        content: "🎯 **Available Commands:**\n\n• `/help` - Show this help menu\n• `/start` - Get started guide\n• `/reset` - Clear conversation\n• `/topics` - Show knowledge areas\n• `/quick` - Quick reference\n• `/examples` - Example questions\n• `/about` - About ModelMate\n• `/feedback` - Provide feedback\n• `/shortcuts` - Keyboard shortcuts\n• `/export` - Export conversation\n\n💡 **Pro Tip:** Type any command and press Enter!",
        suggestions: ["/start", "/topics", "/examples", "/quick"]
      })
    },
    '/start': {
      description: 'Get started with ModelMate',
      handler: () => ({
        content: "🚀 **Welcome to ModelMate!**\n\nHere's how to get started:\n\n1. **Create Projects** - Use the Projects tab to start new projects\n2. **Generate Diagrams** - Ask me about UML diagrams\n3. **Learn SDLC** - I can explain development processes\n4. **Get Help** - Ask any questions about the platform\n\n🎯 **Try asking:**\n• \"How to create a new project?\"\n• \"What is a class diagram?\"\n• \"Explain SDLC phases\"",
        suggestions: ["How to create a project?", "What are UML diagrams?", "Show me SDLC phases"]
      })
    },
    '/reset': {
      description: 'Clear conversation',
      handler: () => {
        handleClearChat();
        return {
          content: "🔄 **Conversation Reset!**\n\nYour chat history has been cleared. How can I help you today?",
          suggestions: ["/start", "/topics", "/help", "What is SDLC?"]
        };
      }
    },
    '/topics': {
      description: 'Show knowledge areas',
      handler: () => ({
        content: "📚 **My Knowledge Areas:**\n\n🔄 **SDLC & Development (25 topics)**\n• SDLC phases and models\n• Waterfall, Agile, Iterative\n• Requirements and testing\n\n📊 **UML & Diagrams (20 topics)**\n• Class, Use Case, Sequence diagrams\n• UML relationships and notation\n• Diagram best practices\n\n🤖 **ModelMate Platform (15 topics)**\n• AI diagram generation\n• Dataset and embeddings\n• Platform features\n\n❓ **Ask me anything from these areas!**",
        suggestions: ["SDLC phases", "UML diagrams", "ModelMate features", "Class diagrams"]
      })
    },
    '/quick': {
      description: 'Quick reference guide',
      handler: () => ({
        content: "⚡ **Quick Reference:**\n\n🔧 **SDLC Phases:**\nRequirements → Design → Implementation → Testing → Deployment → Maintenance\n\n📊 **UML Diagrams:**\n• **Structural:** Class, Component, Deployment\n• **Behavioral:** Use Case, Sequence, Activity\n\n🤖 **ModelMate:**\n• AI-powered diagram generation\n• Natural language prompts\n• Interactive editing\n\n💡 **Commands:** Type `/help` for all commands",
        suggestions: ["Explain SDLC", "What is UML?", "ModelMate workflow", "/examples"]
      })
    },
    '/examples': {
      description: 'Show example questions',
      handler: () => ({
        content: "💡 **Example Questions You Can Ask:**\n\n🔄 **SDLC Examples:**\n• \"What is the full form of SDLC?\"\n• \"Explain the difference between Agile and Waterfall\"\n• \"What is verification and validation?\"\n\n📊 **UML Examples:**\n• \"What is a class diagram used for?\"\n• \"Explain sequence diagrams\"\n• \"What are UML relationships?\"\n\n🤖 **ModelMate Examples:**\n• \"How does ModelMate generate diagrams?\"\n• \"What are embeddings in AI?\"\n• \"Explain the ModelMate workflow\"",
        suggestions: ["What is SDLC?", "Explain UML", "How does ModelMate work?", "/topics"]
      })
    },
    '/about': {
      description: 'About ModelMate platform',
      handler: () => ({
        content: "🤖 **About ModelMate**\n\nModelMate is an AI-powered platform for:\n\n✨ **Features:**\n• Automated UML diagram generation\n• Natural language to diagram conversion\n• Comprehensive SDLC guidance\n• Interactive learning experience\n\n🎯 **Purpose:**\n• Accelerate software design\n• Improve team collaboration\n• Enhance learning outcomes\n• Standardize development processes\n\n🚀 **Powered by AI** to make software development more accessible and efficient!",
        suggestions: ["ModelMate features", "How to use ModelMate?", "AI diagram generation", "/start"]
      })
    },
    '/feedback': {
      description: 'Provide feedback',
      handler: () => ({
        content: "💬 **We Value Your Feedback!**\n\n📝 **How to provide feedback:**\n• Use the feedback form in Settings\n• Email: support@modelmate.ai\n• GitHub issues: Report bugs or feature requests\n\n⭐ **What we'd love to know:**\n• How can we improve the chatbot?\n• What features are missing?\n• Any bugs or issues?\n• General user experience\n\n🙏 **Thank you for helping us improve!**",
        suggestions: ["Report a bug", "Feature request", "General feedback", "/help"]
      })
    },
    '/shortcuts': {
      description: 'Keyboard shortcuts',
      handler: () => ({
        content: "⌨️ **Keyboard Shortcuts:**\n\n**Chat Controls:**\n• `Enter` - Send message\n• `Shift + Enter` - New line\n• `Ctrl + L` - Clear chat (/reset)\n• `Esc` - Close chat\n\n**Quick Commands:**\n• `Ctrl + /` - Show commands\n• `Ctrl + H` - Help menu\n• `Ctrl + R` - Reset conversation\n\n**Navigation:**\n• `Tab` - Focus input\n• `↑/↓` - Browse message history",
        suggestions: ["Practice shortcuts", "More shortcuts", "/help", "Chat tips"]
      })
    },
    '/export': {
      description: 'Export conversation',
      handler: () => {
        const exportData = {
          timestamp: new Date().toISOString(),
          messages: messages,
          user: 'Anonymous',
          session: 'HelpBot Chat'
        };
        
        const blob = new Blob([JSON.stringify(exportData, null, 2)], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `modelmate-chat-${new Date().toISOString().split('T')[0]}.json`;
        a.click();
        URL.revokeObjectURL(url);
        
        return {
          content: "📥 **Chat Exported!**\n\nYour conversation has been downloaded as a JSON file.\n\n📋 **Export includes:**\n• All messages and timestamps\n• Suggestions and responses\n• Session metadata\n\n💡 **Use this to:**\n• Share conversations with team\n• Keep record of learnings\n• Report issues with context",
          suggestions: ["Continue chatting", "/reset", "/feedback", "Export another"]
        };
      }
    }
  }), [messages, handleClearChat]); // Dependencies for commands that use state

  // Handle command execution
  const handleCommand = (command) => {
    const commandHandler = commands[command];
    if (commandHandler) {
      const result = commandHandler.handler();
      return {
        content: result.content,
        suggestions: result.suggestions || []
      };
    }
    return null;
  };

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
    const originalMessage = inputMessage;
    setInputMessage('');
    setIsTyping(true);

    // Check if it's a command
    if (originalMessage.startsWith('/')) {
      const command = originalMessage.split(' ')[0].toLowerCase();
      const commandResponse = handleCommand(command);
      
      if (commandResponse) {
        // Immediate command response
        const botMessage = {
          id: Date.now() + 1,
          type: 'bot',
          content: commandResponse.content,
          timestamp: new Date(),
          suggestions: commandResponse.suggestions,
          isCommand: true
        };
        
        setMessages(prev => [...prev, botMessage]);
        setIsTyping(false);
        return;
      } else {
        // Unknown command
        const unknownCommandMessage = {
          id: Date.now() + 1,
          type: 'bot',
          content: `❌ **Unknown command:** \`${command}\`\n\nType \`/help\` to see all available commands.\n\n💡 **Did you mean:**\n• \`/help\` - Show commands\n• \`/start\` - Get started\n• \`/topics\` - Knowledge areas`,
          timestamp: new Date(),
          suggestions: ["/help", "/start", "/topics", "Ask a question instead"],
          isCommand: true
        };
        
        setMessages(prev => [...prev, unknownCommandMessage]);
        setIsTyping(false);
        return;
      }
    }

  // Regular message processing
  // Simulate API call delay
  await new Promise(resolve => setTimeout(resolve, 1500));

  // Use the captured originalMessage (not the cleared inputMessage) for matching
  const query = (originalMessage || '').toLowerCase();
  let response = botResponses.default;

  // Enhanced query matching for comprehensive training questions
  const queryMatchers = [
      // SDLC Fundamentals
      { keys: ['full form of sdlc', 'sdlc stands for', 'what does sdlc mean'], response: 'what is the full form of sdlc' },
      { keys: ['phases of sdlc', 'sdlc phases', 'stages of sdlc', 'name the phases'], response: 'name the phases of the sdlc' },
      { keys: ['requirement analysis', 'requirements analysis', 'purpose of requirement'], response: 'what is the purpose of the requirement analysis phase' },
      { keys: ['functional and non-functional', 'functional vs non-functional', 'difference between functional'], response: 'explain the difference between functional and non-functional requirements' },
      { keys: ['waterfall model', 'what is waterfall', 'waterfall methodology'], response: 'what is the waterfall model' },
      { keys: ['agile vs waterfall', 'agile differ from waterfall', 'difference between agile'], response: 'how does the agile model differ from the waterfall model' },
      { keys: ['iterative model', 'what is iterative', 'iterative development'], response: 'what is the iterative model in sdlc' },
      { keys: ['verification and validation', 'verification vs validation', 'define verification'], response: 'define verification and validation' },
      
      // UML & Diagrams
      { keys: ['what is uml', 'uml stands for', 'unified modeling language'], response: 'what is uml' },
      { keys: ['use case diagram', 'what is use case', 'use case diagrams'], response: 'what is a use case diagram' },
      { keys: ['class diagram', 'what is class diagram', 'class diagrams used for'], response: 'what is a class diagram used for' },
      { keys: ['sequence diagram', 'what is sequence', 'sequence diagrams'], response: 'what is a sequence diagram' },
      { keys: ['activity diagram', 'what is activity', 'activity diagrams'], response: 'what is an activity diagram' },
      { keys: ['aggregation and composition', 'aggregation vs composition', 'difference between aggregation'], response: 'explain the difference between functional and non-functional requirements' },
      
      // ModelMate Concepts
      { keys: ['what is modelmate', 'modelmate platform', 'about modelmate'], response: 'what is modelmate' },
      { keys: ['purpose of modelmate', 'modelmate purpose', 'why use modelmate'], response: 'explain the purpose of modelmate' },
      { keys: ['types of diagrams', 'diagrams can modelmate generate', 'modelmate diagram types'], response: 'what types of diagrams can modelmate generate' },
      { keys: ['what is dataset', 'dataset in modelmate', 'dataset concepts'], response: 'what is a dataset in the context of modelmate' },
      { keys: ['what are embeddings', 'embeddings in ai', 'text embeddings'], response: 'what are embeddings' },
      { keys: ['project exists in dataset', 'check project dataset', 'dataset matching'], response: 'how does modelmate check if a project exists in the dataset' },
      { keys: ['end-to-end workflow', 'complete workflow', 'modelmate workflow'], response: 'describe the complete end-to-end workflow of modelmate' },
      
      // General questions
      { keys: ['create new project', 'how to create project', 'start new project'], response: 'how to create a new project' },
      { keys: ['sdlc phases', 'explain sdlc', 'sdlc explanation'], response: 'name the phases of the sdlc' },
      { keys: ['class diagrams', 'about class diagrams', 'class diagram explanation'], response: 'what is a class diagram used for' },
      { keys: ['project management', 'management tips', 'project tips'], response: 'project management tips' }
    ];

    // Find matching response using originalMessage
    for (const matcher of queryMatchers) {
      if (matcher.keys.some(key => query.includes(key))) {
        response = botResponses[matcher.response] || botResponses.default;
        break;
      }
    }

    // Fallback: try direct key matching
    if (response === botResponses.default) {
      for (const [key, value] of Object.entries(botResponses)) {
        if (key !== 'default' && query.includes(key)) {
          response = value;
          break;
        }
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
    // Map suggestion text to canonical internal query when possible
    const key = suggestion.toLowerCase();
    const mapped = suggestionMap[key] || suggestion;
    setInputMessage(mapped);
    // small delay so input updates before send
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

  // Handle key press
  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
    
    // Keyboard shortcuts
    if (e.ctrlKey || e.metaKey) {
      switch (e.key) {
        case 'l':
          e.preventDefault();
          handleClearChat();
          break;
        case '/':
          e.preventDefault();
          setInputMessage('/help ');
          break;
        case 'h':
          e.preventDefault();
          setInputMessage('/help');
          setTimeout(() => handleSendMessage(), 100);
          break;
        case 'r':
          e.preventDefault();
          setInputMessage('/reset');
          setTimeout(() => handleSendMessage(), 100);
          break;
        default:
          break;
      }
    }
    
    // Escape to close chat
    if (e.key === 'Escape') {
      setIsOpen(false);
    }
  };

  // Update command suggestions when input changes
  useEffect(() => {
    const getCommandSuggestions = (input) => {
      if (!input.startsWith('/')) return [];
      
      const commandNames = Object.keys(commands);
      const query = input.toLowerCase();
      
      return commandNames.filter(cmd => 
        cmd.toLowerCase().startsWith(query) && cmd !== query
      ).slice(0, 5);
    };

    if (inputMessage.startsWith('/')) {
      setCommandSuggestions(getCommandSuggestions(inputMessage));
    } else {
      setCommandSuggestions([]);
    }
  }, [inputMessage, commands]);

  // Handle suggestion click for commands
  const handleCommandSuggestionClick = (command) => {
    setInputMessage(command + ' ');
    setCommandSuggestions([]);
    setTimeout(() => inputRef.current?.focus(), 100);
  };

  // Suggestion -> canonical query mapping to ensure suggestions trigger correct responses
  const suggestionMap = useMemo(() => ({
    // Commands (no transformation needed)
    '/help': '/help',
    '/start': '/start',
    '/reset': '/reset',
    '/topics': '/topics',
    '/quick': '/quick',
    '/examples': '/examples',
    '/about': '/about',
    '/feedback': '/feedback',
    '/shortcuts': '/shortcuts',
    '/export': '/export',

    // Welcome/initial suggestions
    'what is the full form of sdlc?': 'what is the full form of sdlc',
    'what is uml?': 'what is uml',
    'what is modelmate?': 'what is modelmate',

    // SDLC suggestions (exact matches from botResponses)
    'name the phases of the sdlc': 'name the phases of the sdlc',
    'what is the waterfall model?': 'what is the waterfall model',
    'how does agile differ from waterfall?': 'how does the agile model differ from the waterfall model',
    'what is the purpose of the requirement analysis phase?': 'what is the purpose of the requirement analysis phase',
    'explain the difference between functional and non-functional requirements': 'explain the difference between functional and non-functional requirements',
    'define verification and validation': 'define verification and validation',
    'what is the iterative model in sdlc?': 'what is the iterative model in sdlc',

    // UML suggestions (exact matches)
    'what is a class diagram used for?': 'what is a class diagram used for',
    'what is a use case diagram?': 'what is a use case diagram',
    'what is a sequence diagram?': 'what is a sequence diagram',
    'what is an activity diagram?': 'what is an activity diagram',

    // ModelMate suggestions (exact matches)
    'explain the purpose of modelmate': 'explain the purpose of modelmate',
    'what types of diagrams can modelmate generate?': 'what types of diagrams can modelmate generate',
    'what is a dataset in the context of modelmate?': 'what is a dataset in the context of modelmate',
    'what are embeddings?': 'what are embeddings',
    'how does modelmate check if a project exists in the dataset?': 'how does modelmate check if a project exists in the dataset',
    'describe the complete end-to-end workflow of modelmate': 'describe the complete end-to-end workflow of modelmate',

    // Generic/other suggestions
    'how to create a new project': 'how to create a new project',
    'project management tips': 'project management tips'
  }), []);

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
                                    : message.isCommand 
                                    ? 'bg-gradient-to-r from-blue-50 to-purple-50 border border-blue-200 dark:from-blue-900/20 dark:to-purple-900/20 dark:border-blue-800'
                                    : 'bg-muted'
                                }`}>
                                  {message.isCommand && (
                                    <div className="flex items-center gap-1 mb-2 text-xs text-blue-600 dark:text-blue-400">
                                      <Code className="h-3 w-3" />
                                      <span>Command Response</span>
                                    </div>
                                  )}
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
                        {/* Command Suggestions */}
                        {commandSuggestions.length > 0 && (
                          <div className="mb-2 p-2 bg-muted/50 rounded-lg border">
                            <div className="text-xs text-muted-foreground mb-1">💡 Command suggestions:</div>
                            <div className="flex flex-wrap gap-1">
                              {commandSuggestions.map((command, index) => (
                                <Button
                                  key={index}
                                  variant="ghost"
                                  size="sm"
                                  className="text-xs h-6 px-2 bg-background/80 hover:bg-primary/10"
                                  onClick={() => handleCommandSuggestionClick(command)}
                                >
                                  {command}
                                </Button>
                              ))}
                            </div>
                          </div>
                        )}
                        
                        <div className="flex items-center space-x-2">
                          <div className="flex-1 relative">
                            <Input
                              ref={inputRef}
                              placeholder="Ask about SDLC, UML, ModelMate... or try /help"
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
                              <Code className="h-3 w-3" />
                              <span>Try /help</span>
                            </span>
                            <span className="flex items-center space-x-1">
                              <HelpCircle className="h-3 w-3" />
                              <span>24/7 Support</span>
                            </span>
                          </div>
                          <Badge variant="secondary" className="text-xs">
                            v2.0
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

