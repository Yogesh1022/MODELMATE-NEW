import React, { useState, useEffect, useMemo } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '@/contexts/AuthContext';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { 
  User, 
  LogOut, 
  Sparkles,
  Globe,
  Smartphone,
  Shield,
  BarChart3,
  Blocks,
  Code,
  Cpu,
  FolderOpen,
  Clock,
  Users,
  Database,
  Zap,
  Settings,
  Search,
  Filter
} from 'lucide-react';
import LoadingSpinner from '@/components/LoadingSpinner';
import HelpBot from '@/components/HelpBot';
import ProjectSelector from './ProjectSelector';
import ProjectDetails from './ProjectDetails';
import SDLCTimeline from './SDLCTimeline';
import DiagramViewer from './DiagramViewer';
import DiagramGeneration from './DiagramGeneration';
import { fetchProjectByTitle, fetchAllProjects } from '@/lib/projectApi';

const DebugDashboard = () => {
  const { user: authUser, isAuthenticated, isLoading: authLoading, logout } = useAuth();
  const [aiProjectData, setAiProjectData] = useState(null);
  const [allProjectsData, setAllProjectsData] = useState([]);
  const [dataLoading, setDataLoading] = useState(false);
  const [selectedProject, setSelectedProject] = useState(null);
  const [selectedCategory, setSelectedCategory] = useState(null);
  const [activeTab, setActiveTab] = useState('overview');
  
  const navigate = useNavigate();

  // Project categories with icons and descriptions - memoized to prevent infinite re-renders
  const projectCategories = useMemo(() => {
    // Define category configuration with all needed information
    const categoryConfig = {
      'Artificial Intelligence': { id: 'ai', icon: Sparkles, color: 'bg-purple-500', desc: 'Machine learning, neural networks, and AI applications' },
      'Web Development': { id: 'web_development', icon: Globe, color: 'bg-blue-500', desc: 'Frontend, backend, and full-stack web applications' },
      'App Development': { id: 'mobile', icon: Smartphone, color: 'bg-green-500', desc: 'iOS, Android, and cross-platform mobile apps' },
      'Cyber Security': { id: 'security', icon: Shield, color: 'bg-red-500', desc: 'Security tools, penetration testing, and protection systems' },
      'Data Science': { id: 'data_science', icon: BarChart3, color: 'bg-orange-500', desc: 'Data analysis, visualization, and business intelligence' },
      'Blockchain': { id: 'blockchain', icon: Blocks, color: 'bg-yellow-500', desc: 'Cryptocurrency, smart contracts, and DeFi applications' },
      'Internet of Things': { id: 'iot', icon: Cpu, color: 'bg-indigo-500', desc: 'Connected devices, sensors, and IoT ecosystems' },
      'Software Engineering': { id: 'software_engineering', icon: Code, color: 'bg-teal-500', desc: 'System design, architecture, and enterprise software' },
      'Machine Learning': { id: 'ml', icon: Sparkles, color: 'bg-purple-600', desc: 'Advanced ML algorithms, deep learning, and AI research' },
      'AWS Cloud': { id: 'aws_cloud', icon: Database, color: 'bg-orange-600', desc: 'Amazon Web Services cloud computing and infrastructure' },
      'Game Development': { id: 'game_dev', icon: Zap, color: 'bg-pink-500', desc: 'Video game development, engines, and interactive media' },
      'Networking & Communication': { id: 'networking', icon: Globe, color: 'bg-cyan-500', desc: 'Network protocols, communication systems, and connectivity' },
      'DevOps': { id: 'devops', icon: Settings, color: 'bg-slate-500', desc: 'Development operations, CI/CD, and infrastructure automation' },
      'Data Analytics': { id: 'data_analytics', icon: BarChart3, color: 'bg-amber-500', desc: 'Data analysis, reporting, and business intelligence' },
      'FinTech (Financial Technology)': { id: 'fintech', icon: Blocks, color: 'bg-emerald-500', desc: 'Financial technology, payments, and banking solutions' },
      'HealthTech / Healthcare IT': { id: 'healthtech', icon: Shield, color: 'bg-rose-500', desc: 'Healthcare technology, medical software, and health informatics' }
    };

    // Return default categories if no data is loaded
    if (!allProjectsData?.length) {
      return Object.entries(categoryConfig).map(([name, config]) => ({
        id: config.id,
        name,
        icon: config.icon,
        color: config.color,
        description: config.desc,
        count: 0,
        key: `default_${config.id}`
      }));
    }

    // Map domain data to categories
    return allProjectsData.map((domain, index) => {
      const domainName = domain.metadata?.domain || 'Unknown Domain';
      const config = categoryConfig[domainName] || {
        id: `unknown_${index}`,
        icon: Code,
        color: 'bg-gray-500',
        desc: `${domainName} projects and applications`
      };

      return {
        id: config.id,
        name: domainName,
        icon: config.icon,
        color: config.color,
        description: domain.metadata?.description || config.desc,
        count: domain.projects?.length || 0,
        key: `${config.id}_${index}`,
        realData: domain
      };
    });
  }, [allProjectsData]);


//   // Load user data on component mount
//   useEffect(() => {
//     // Use AuthContext instead of localStorage
//     if (!authLoading) {
//       if (isAuthenticated && authUser) {
//         setUser(authUser);
//         setIsLoading(false);
//       } else {
//         navigate('/login');
//       }
//     }
//   }, [authUser, isAuthenticated, authLoading, navigate]);

// Project categories configuration removed - now defined in the useMemo hook above

  // Project data loading is handled by loadDashboardData
    // In DebugDashboard.jsx, line 148
// In DebugDashboard.jsx, from line 174 to 210
// In DebugDashboard.jsx, from line 174 to 210

useEffect(() => {
    let isMounted = true;
    
    const loadDashboardData = async () => {
      try {
        if (!isMounted) return;
        setDataLoading(true);
        
        const response = await fetch('http://localhost:8000/api/projects/all_domains');
        if (!response.ok) {
          throw new Error('Failed to fetch all domain data.');
        }
        const data = await response.json();

        if (isMounted) {
          const allDomains = data.domains;
          setAllProjectsData(allDomains);
          
          const aiDomain = allDomains.find(d => d.metadata.domain === 'Artificial Intelligence');
          setAiProjectData(aiDomain || null);
        }
      } catch (error) {
        if (isMounted) {
          console.error('Error loading dashboard data:', error);
          setAiProjectData(null);
          setAllProjectsData([]);
        }
      } finally {
        if (isMounted) {
          setDataLoading(false);
        }
      }
    };
    
    // Load data immediately when component mounts
    loadDashboardData();
    
    return () => {
      isMounted = false;
    };
}, []); // No dependencies as this should only run once on mount

  // Data is loaded via loadDashboardData effect

  // Handle logout
  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  // Handle project selection
  const handleProjectSelect = (project) => {
    setSelectedProject(project);
    setActiveTab('project-details');
  };

  // Handle category selection
  const handleCategorySelect = (categoryId) => {
    // Find the full category object
    const fullCategory = projectCategories.find(cat => cat.id === categoryId);
    setSelectedCategory(fullCategory || categoryId);
    setActiveTab('projects');
  };

  // Handle SDLC view
  const handleViewSDLC = () => {
    setActiveTab('sdlc');
  };

  // Show loading while auth is loading
  if (authLoading) {
    return <LoadingSpinner message="Loading dashboard..." />;
  }

  // If auth is done loading but user is not authenticated, redirect
  if (!isAuthenticated) {
    navigate('/login');
    return null;
  }

  // Show loading while data is being fetched
  if (dataLoading) {
    return <LoadingSpinner message="Loading project data..." />;
  }

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b border-border bg-card/50 backdrop-blur-sm sticky top-0 z-40">
        <div className="container mx-auto px-4 py-3">
          <div className="flex items-center justify-between">
            {/* Logo and Title */}
            <div className="flex items-center space-x-3">
              <div className="w-8 h-8 bg-primary rounded-lg flex items-center justify-center">
                <Code className="h-4 w-4 text-primary-foreground" />
              </div>
              <div>
                <h1 className="text-lg font-semibold">ModelMate Dashboard</h1>
                <p className="text-xs text-muted-foreground">Complete Project Management System</p>
              </div>
            </div>

            {/* User Actions */}
            <div className="flex items-center space-x-4">
              {/* Dashboard Stats */}
              <div className="hidden md:flex items-center space-x-4 text-sm text-muted-foreground">
                <div className="flex items-center space-x-1">
                  <FolderOpen className="h-4 w-4" />
                  <span>{allProjectsData.length} Projects</span>
                </div>
                <Button 
                  variant="ghost" 
                  size="sm"
                  onClick={() => navigate('/paperly')}
                  className="flex items-center space-x-1"
                >
                  <Sparkles className="h-4 w-4" />
                  <span>Paperly</span>
                </Button>
              </div>
              
              {/* User Info */}
              <div className="flex items-center space-x-2 text-sm">
                <User className="h-4 w-4" />
                <span>{authUser?.name || authUser?.email}</span>
              </div>
              
              {/* Settings */}
              <Button variant="ghost" size="sm">
                <Settings className="h-4 w-4" />
              </Button>
              
              {/* Logout */}
              <Button variant="outline" size="sm" onClick={handleLogout}>
                <LogOut className="h-4 w-4 mr-2" />
                Logout
              </Button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-6">
        <div className="space-y-6">
          <div>
            <h2 className="text-2xl font-bold mb-2">Welcome to ModelMate</h2>
            <p className="text-muted-foreground">Complete Dashboard - All Features Integrated</p>
          </div>

          {/* Dashboard Tabs */}
          <Tabs value={activeTab} onValueChange={setActiveTab} className="w-full">
            <TabsList className="grid w-full grid-cols-5">
              <TabsTrigger value="overview">Overview</TabsTrigger>
              <TabsTrigger value="projects">Projects</TabsTrigger>
              <TabsTrigger value="project-details" disabled={!selectedProject}>
                Project Details
              </TabsTrigger>
              <TabsTrigger value="sdlc" disabled={!selectedProject}>
                SDLC Timeline
              </TabsTrigger>
              <TabsTrigger value="diagrams" disabled={!selectedProject}>
                Diagrams
              </TabsTrigger>
            </TabsList>

            {/* Overview Tab */}
            <TabsContent value="overview">
              <div className="space-y-6">
                {/* Data Loading Status */}
                <Card>
                  <CardHeader>
                    <CardTitle>System Status</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-2">
                      <p>Data Loading: {dataLoading ? '🔄 Loading...' : '✅ Complete'}</p>
                      <p>AI Project Data: {aiProjectData ? '✅ Loaded' : '❌ Not loaded'}</p>
                      <p>All Projects Data: {allProjectsData.length > 0 ? `✅ ${allProjectsData.length} projects` : '❌ No projects'}</p>
                      {aiProjectData && (
                        <div className="mt-4 p-3 bg-green-50 rounded">
                          <h4 className="font-semibold">AI Project Details:</h4>
                          <p><strong>Title:</strong> {aiProjectData.title}</p>
                          <p><strong>Description:</strong> {aiProjectData.description}</p>
                          <p><strong>Projects:</strong> {aiProjectData.projects?.length || 0}</p>
                        </div>
                      )}
                    </div>
                  </CardContent>
                </Card>

                {/* Project Categories Grid */}
                <div>
                  <h2 className="text-xl font-semibold mb-4">Project Categories</h2>
                  <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                    {projectCategories.map((category) => {
                      const IconComponent = category.icon;
                      return (
                        <Card 
                          key={category.id} 
                          className="cursor-pointer hover:shadow-lg transition-all duration-200"
                          onClick={() => handleCategorySelect(category.id)}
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
                      );
                    })}
                  </div>
                </div>

                {/* Quick Actions */}
                <Card>
                  <CardHeader>
                    <CardTitle>Quick Actions</CardTitle>
                    <CardDescription>Get started with common tasks</CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                      <Button 
                        variant="outline" 
                        className="h-auto py-4"
                        onClick={() => setActiveTab('projects')}
                      >
                        <div className="text-center">
                          <Search className="h-6 w-6 mx-auto mb-2" />
                          <div className="text-sm font-medium">Browse Projects</div>
                          <div className="text-xs text-muted-foreground">Explore available projects</div>
                        </div>
                      </Button>
                      <Button 
                        variant="outline" 
                        className="h-auto py-4"
                        onClick={() => handleCategorySelect('ai')}
                      >
                        <div className="text-center">
                          <Sparkles className="h-6 w-6 mx-auto mb-2" />
                          <div className="text-sm font-medium">AI Projects</div>
                          <div className="text-xs text-muted-foreground">Machine learning projects</div>
                        </div>
                      </Button>
                      <Button 
                        variant="outline" 
                        className="h-auto py-4"
                        onClick={() => handleCategorySelect('web_development')}
                      >
                        <div className="text-center">
                          <Globe className="h-6 w-6 mx-auto mb-2" />
                          <div className="text-sm font-medium">Web Development</div>
                          <div className="text-xs text-muted-foreground">Full-stack applications</div>
                        </div>
                      </Button>
                      <Button 
                        variant="outline" 
                        className="h-auto py-4 bg-gradient-to-br from-purple-500/10 to-blue-500/10 border-purple-300"
                        onClick={() => navigate('/paperly')}
                      >
                        <div className="text-center">
                          <Sparkles className="h-6 w-6 mx-auto mb-2 text-purple-500" />
                          <div className="text-sm font-medium">Paperly</div>
                          <div className="text-xs text-muted-foreground">Research paper analyzer</div>
                        </div>
                      </Button>
                    </div>
                  </CardContent>
                </Card>
              </div>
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
            <TabsContent value="project-details">
              {selectedProject ? (
                <ProjectDetails 
                  project={selectedProject} 
                  onViewSDLC={handleViewSDLC}
                />
              ) : (
                <Card>
                  <CardContent className="text-center py-8">
                    <FolderOpen className="h-12 w-12 mx-auto mb-4 text-muted-foreground" />
                    <p className="text-muted-foreground">Select a project to view details</p>
                  </CardContent>
                </Card>
              )}
            </TabsContent>

            {/* SDLC Timeline Tab */}
            <TabsContent value="sdlc">
              {selectedProject ? (
                <SDLCTimeline 
                  project={selectedProject} 
                  onViewDiagrams={() => setActiveTab('diagrams')}
                />
              ) : (
                <Card>
                  <CardContent className="text-center py-8">
                    <Clock className="h-12 w-12 mx-auto mb-4 text-muted-foreground" />
                    <p className="text-muted-foreground">Select a project to view SDLC timeline</p>
                  </CardContent>
                </Card>
              )}
            </TabsContent>

            {/* Diagrams Tab */}
            <TabsContent value="diagrams">
              {selectedProject ? (
                <DiagramGeneration
                  initialProjectId={selectedProject?.id}
                  initialProjectName={selectedProject?.name}
                  useDatabase={true}
                />
              ) : (
                <Card>
                  <CardContent className="text-center py-8">
                    <Database className="h-12 w-12 mx-auto mb-4 text-muted-foreground" />
                    <p className="text-muted-foreground">Select a project to view diagrams</p>
                  </CardContent>
                </Card>
              )}
            </TabsContent>
          </Tabs>
        </div>
      </main>

      {/* Help Bot */}
      <HelpBot />
    </div>
  );
};

export default DebugDashboard;
