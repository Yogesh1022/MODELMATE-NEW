import React, { useState, useEffect, useMemo } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { useNavigate } from 'react-router-dom';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { 
  User, 
  LogOut, 
  Moon, 
  Sun, 
  Search, 
  Filter,
  Sparkles,
  FolderOpen,
  Clock,
  Users,
  Code,
  Database,
  Shield,
  Smartphone,
  Globe,
  Cpu,
  BarChart3,
  Blocks,
  Zap
} from 'lucide-react';
import { useTheme } from 'next-themes';
import ProjectSelector from './ProjectSelector';
import SDLCTimeline from './SDLCTimeline';
import ProjectDetails from './ProjectDetails';
import DiagramViewer from './DiagramViewer';
import DiagramGeneration from './DiagramGeneration';
import LoadingSpinner from '@/components/LoadingSpinner';
import HelpBot from '@/components/HelpBot';
import { fetchProjectByTitle, fetchAllProjects } from '@/lib/projectApi';

const Dashboard = () => {
  const [user, setUser] = useState(null);
  const [selectedProject, setSelectedProject] = useState(null);
  const [selectedCategory, setSelectedCategory] = useState(null);
  const [activeTab, setActiveTab] = useState('overview');
  const [isLoading, setIsLoading] = useState(true);
  const [aiProjectData, setAiProjectData] = useState(null);
  const [allProjectsData, setAllProjectsData] = useState([]);
  const [dataLoading, setDataLoading] = useState(false);
  
  const navigate = useNavigate();
  const { theme, setTheme } = useTheme();

  // Project categories with icons and descriptions - memoized to prevent infinite re-renders
  const projectCategories = useMemo(() => [
    {
      id: 'ai',
      name: 'Artificial Intelligence',
      icon: Sparkles,
      color: 'bg-purple-500',
      description: aiProjectData ? aiProjectData.description : 'Machine learning, neural networks, and AI applications',
      count: aiProjectData ? (aiProjectData.total_projects || aiProjectData.projects?.length || 0) : 12,
      realData: aiProjectData
    },
    {
      id: 'web',
      name: 'Web Development',
      icon: Globe,
      color: 'bg-blue-500',
      description: 'Frontend, backend, and full-stack web applications',
      count: 18
    },
    {
      id: 'mobile',
      name: 'App Development',
      icon: Smartphone,
      color: 'bg-green-500',
      description: 'iOS, Android, and cross-platform mobile apps',
      count: 8
    },
    {
      id: 'security',
      name: 'Cyber Security',
      icon: Shield,
      color: 'bg-red-500',
      description: 'Security tools, penetration testing, and protection systems',
      count: 6
    },
    {
      id: 'data',
      name: 'Data Science',
      icon: BarChart3,
      color: 'bg-orange-500',
      description: 'Data analysis, visualization, and business intelligence',
      count: 10
    },
    {
      id: 'blockchain',
      name: 'Blockchain',
      icon: Blocks,
      color: 'bg-yellow-500',
      description: 'Cryptocurrency, smart contracts, and DeFi applications',
      count: 4
    },
    {
      id: 'iot',
      name: 'Internet of Things',
      icon: Cpu,
      color: 'bg-indigo-500',
      description: 'Connected devices, sensors, and IoT ecosystems',
      count: 7
    },
    {
      id: 'software',
      name: 'Software Engineering',
      icon: Code,
      color: 'bg-teal-500',
      description: 'System design, architecture, and enterprise software',
      count: 15
    }
  ], [aiProjectData]);

  // Load user data on component mount
  useEffect(() => {
    const loadUserData = async () => {
      try {
        const currentUser = localStorage.getItem('currentUser');
        if (currentUser) {
          setUser(JSON.parse(currentUser));
        } else {
          navigate('/login');
        }
      } catch (error) {
        console.error('Error loading user data:', error);
        navigate('/login');
      } finally {
        setIsLoading(false);
      }
    };

    loadUserData();
  }, [navigate]);

  // Load project data from database - with circuit breaker to prevent infinite loops
  useEffect(() => {
    let isMounted = true;
    
    const loadProjectData = async () => {
      try {
        if (!isMounted) return;
        setDataLoading(true);
        console.log('Loading project data - timestamp:', Date.now());
        
        // Add a small delay to prevent rapid-fire requests
        await new Promise(resolve => setTimeout(resolve, 100));
        
        if (!isMounted) return;
        
        // Fetch the Artificial Intelligence project
        const aiProject = await fetchProjectByTitle('Artificial Intelligent');
        if (!isMounted) return;
        console.log('AI Project loaded:', aiProject);
        setAiProjectData(aiProject);
        
        // Fetch all projects for additional context  
        const allProjects = await fetchAllProjects();
        if (!isMounted) return;
        console.log('Dashboard: All projects loaded:', allProjects);
        console.log('Dashboard: All projects type:', typeof allProjects);
        console.log('Dashboard: All projects length:', allProjects?.length);
        if (allProjects && allProjects.length > 0) {
          console.log('Dashboard: First project sample:', allProjects[0]);
        }
        setAllProjectsData(allProjects);
        
      } catch (error) {
        if (!isMounted) return;
        console.error('Error loading project data:', error);
        // Set fallback data to prevent infinite retries
        setAiProjectData(null);
        setAllProjectsData([]);
      } finally {
        if (isMounted) {
          setDataLoading(false);
        }
      }
    };

    // Only load data if we haven't loaded it yet
    if (!aiProjectData && !allProjectsData.length && !dataLoading) {
      loadProjectData();
    }
    
    return () => {
      isMounted = false;
    };
  }, []); // Keep empty dependency array

  // Handle logout
  const handleLogout = () => {
    localStorage.removeItem('currentUser');
    navigate('/login');
  };

  // Handle project selection
  const handleProjectSelect = (project) => {
    setSelectedProject(project);
    setActiveTab('details');
  };

  // Handle category selection
  const handleCategorySelect = (category) => {
    setSelectedCategory(category);
    setSelectedProject(null);
    setActiveTab('projects');
  };

  if (isLoading) {
    return <LoadingSpinner message="Loading dashboard..." />;
  }

  if (!user) {
    return <LoadingSpinner message="Loading user data..." />;
  }

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b border-border bg-card/50 backdrop-blur-sm sticky top-0 z-40">
        <div className="container mx-auto px-4 py-3">
          <div className="flex items-center justify-between">
            {/* Logo and Title */}
            <div className="flex items-center space-x-3">
              <motion.div
                initial={{ rotate: 0 }}
                animate={{ rotate: 360 }}
                transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
                className="w-8 h-8 bg-primary rounded-full flex items-center justify-center"
              >
                <Code className="h-4 w-4 text-primary-foreground" />
              </motion.div>
              <div>
                <h1 className="text-xl font-bold text-foreground">Modelmate</h1>
                <p className="text-xs text-muted-foreground">Your Ultimate Software Development Guiding 
Companion</p>
              </div>
            </div>

            {/* User Info and Actions */}
            <div className="flex items-center space-x-3">
              {/* Theme Toggle */}
              <Button
                variant="outline"
                size="sm"
                onClick={() => setTheme(theme === 'dark' ? 'light' : 'dark')}
              >
                {theme === 'dark' ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
              </Button>

              {/* User Info */}
              <div className="flex items-center space-x-2">
                <div className="w-8 h-8 bg-primary rounded-full flex items-center justify-center">
                  <User className="h-4 w-4 text-primary-foreground" />
                </div>
                <div className="hidden sm:block">
                  <p className="text-sm font-medium text-foreground">{user?.username}</p>
                  <p className="text-xs text-muted-foreground">{user?.email}</p>
                </div>
              </div>

              {/* Logout Button */}
              <Button
                variant="outline"
                size="sm"
                onClick={handleLogout}
                className="text-destructive hover:text-destructive"
              >
                <LogOut className="h-4 w-4" />
                <span className="hidden sm:inline ml-2">Logout</span>
              </Button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-6">
        <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-6">
          {/* Tab Navigation */}
          <TabsList className="grid w-full grid-cols-5">
            <TabsTrigger value="overview">Overview</TabsTrigger>
            <TabsTrigger value="projects">Projects</TabsTrigger>
            <TabsTrigger value="details" disabled={!selectedProject}>Details</TabsTrigger>
            <TabsTrigger value="timeline" disabled={!selectedProject}>SDLC</TabsTrigger>
            <TabsTrigger value="diagrams" disabled={!selectedProject}>Diagrams</TabsTrigger>
          </TabsList>

          {/* Overview Tab */}
          <TabsContent value="overview" className="space-y-6">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5 }}
            >
              {/* Welcome Section */}
              <Card className="bg-gradient-to-r from-primary/10 to-secondary/10 border-primary/20">
                <CardHeader>
                  <CardTitle className="text-2xl">
                    Welcome back, {user?.username}! 👋
                  </CardTitle>
                  <CardDescription className="text-base">
                    Ready to manage your software development projects? Choose a category below to get started.
                  </CardDescription>
                </CardHeader>
              </Card>

              {/* Stats Cards */}
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <Card>
                  <CardContent className="p-6">
                    <div className="flex items-center space-x-2">
                      <FolderOpen className="h-5 w-5 text-primary" />
                      <div>
                        <p className="text-2xl font-bold">
                          {projectCategories.reduce((sum, cat) => sum + cat.count, 0)}
                        </p>
                        <p className="text-sm text-muted-foreground">Total Projects</p>
                      </div>
                    </div>
                  </CardContent>
                </Card>
                
                <Card>
                  <CardContent className="p-6">
                    <div className="flex items-center space-x-2">
                      <Users className="h-5 w-5 text-green-500" />
                      <div>
                        <p className="text-2xl font-bold">8</p>
                        <p className="text-sm text-muted-foreground">Categories</p>
                      </div>
                    </div>
                  </CardContent>
                </Card>
                
                <Card>
                  <CardContent className="p-6">
                    <div className="flex items-center space-x-2">
                      <Clock className="h-5 w-5 text-orange-500" />
                      <div>
                        <p className="text-2xl font-bold">24/7</p>
                        <p className="text-sm text-muted-foreground">AI Assistant</p>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </div>

              {/* Project Categories Grid */}
              <div>
                <h2 className="text-xl font-semibold mb-4">Project Categories</h2>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                  {projectCategories.map((category) => {
                    const IconComponent = category.icon;
                    return (
                      <motion.div
                        key={category.id}
                        whileHover={{ scale: 1.02 }}
                        whileTap={{ scale: 0.98 }}
                      >
                        <Card 
                          className="cursor-pointer hover:shadow-lg transition-all duration-200 border-2 hover:border-primary/50"
                          onClick={() => handleCategorySelect(category)}
                        >
                          <CardContent className="p-4">
                            <div className="flex items-start space-x-3">
                              <div className={`w-10 h-10 ${category.color} rounded-lg flex items-center justify-center`}>
                                <IconComponent className="h-5 w-5 text-white" />
                              </div>
                              <div className="flex-1 min-w-0">
                                <h3 className="font-semibold text-sm mb-1">{category.name}</h3>
                                <p className="text-xs text-muted-foreground mb-2 line-clamp-2">
                                  {category.description}
                                </p>
                                <Badge variant="secondary" className="text-xs">
                                  {category.count} projects
                                </Badge>
                              </div>
                            </div>
                          </CardContent>
                        </Card>
                      </motion.div>
                    );
                  })}
                </div>
              </div>
            </motion.div>
          </TabsContent>

          {/* Projects Tab */}
          <TabsContent value="projects">
            <ProjectSelector
              selectedCategory={selectedCategory}
              onProjectSelect={handleProjectSelect}
              onCategoryChange={setSelectedCategory}
              aiProjectData={aiProjectData}
              allProjectsData={allProjectsData}
              dataLoading={dataLoading}
            />
          </TabsContent>

          {/* Project Details Tab */}
          <TabsContent value="details">
            {selectedProject && (
              <ProjectDetails
                project={selectedProject}
                onViewSDLC={() => setActiveTab('timeline')}
              />
            )}
          </TabsContent>

          {/* SDLC Timeline Tab */}
          <TabsContent value="timeline">
            {selectedProject && (
              <SDLCTimeline 
                project={selectedProject} 
                onViewDiagrams={() => setActiveTab('diagrams')}
              />
            )}
          </TabsContent>

          {/* Diagrams Tab */}
          <TabsContent value="diagrams">
            {selectedProject && (
              <DiagramGeneration
                initialProjectId={selectedProject?.id}
                initialProjectName={selectedProject?.name}
                useDatabase={true}
              />
            )}
          </TabsContent>
        </Tabs>
      </main>

      {/* Floating Help Bot */}
      <HelpBot />
    </div>
  );
};

export default Dashboard;

