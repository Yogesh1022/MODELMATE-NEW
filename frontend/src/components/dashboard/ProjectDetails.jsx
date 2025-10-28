import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Progress } from '@/components/ui/progress';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { 
  Star, 
  Clock, 
  Users, 
  Code, 
  BookOpen, 
  Lightbulb,
  CheckCircle,
  CheckCircle2,
  Circle,
  ArrowRight,
  Download,
  Share,
  Heart,
  GitBranch,
  Database,
  Server,
  Smartphone,
  Globe,
  Shield,
  Zap,
  FileImage
} from 'lucide-react';
import DiagramGeneration from './DiagramGeneration';

const ProjectDetails = ({ project, onViewSDLC }) => {
  const [isFavorited, setIsFavorited] = useState(false);

  // Mock detailed project data
  const getProjectDetails = (project) => {
    const baseDetails = {
      overview: project.description,
      objectives: [
        'Understand core requirements and user needs',
        'Design scalable and maintainable architecture',
        'Implement robust and secure functionality',
        'Ensure optimal performance and user experience',
        'Deploy and maintain the application'
      ],
      technologies: project.tags,
      concepts: [],
      sdlcPhases: [
        {
          name: 'Requirements Analysis',
          description: 'Gather and analyze project requirements',
          duration: '1-2 weeks',
          status: 'completed',
          tasks: [
            'Stakeholder interviews',
            'User story creation',
            'Requirements documentation',
            'Acceptance criteria definition'
          ]
        },
        {
          name: 'System Design',
          description: 'Design system architecture and components',
          duration: '2-3 weeks',
          status: 'in-progress',
          tasks: [
            'Architecture design',
            'Database schema design',
            'API specification',
            'UI/UX mockups'
          ]
        },
        {
          name: 'Implementation',
          description: 'Code development and integration',
          duration: '4-8 weeks',
          status: 'pending',
          tasks: [
            'Frontend development',
            'Backend development',
            'Database implementation',
            'Third-party integrations'
          ]
        },
        {
          name: 'Testing',
          description: 'Quality assurance and testing',
          duration: '2-3 weeks',
          status: 'pending',
          tasks: [
            'Unit testing',
            'Integration testing',
            'User acceptance testing',
            'Performance testing'
          ]
        },
        {
          name: 'Deployment',
          description: 'Production deployment and launch',
          duration: '1-2 weeks',
          status: 'pending',
          tasks: [
            'Environment setup',
            'Deployment automation',
            'Monitoring setup',
            'Go-live activities'
          ]
        },
        {
          name: 'Maintenance',
          description: 'Ongoing support and updates',
          duration: 'Ongoing',
          status: 'pending',
          tasks: [
            'Bug fixes',
            'Feature enhancements',
            'Performance optimization',
            'Security updates'
          ]
        }
      ]
    };

    // Add category-specific concepts
    switch (project.category) {
      case 'ai':
        baseDetails.concepts = [
          'Machine Learning Algorithms',
          'Neural Networks',
          'Natural Language Processing',
          'Computer Vision',
          'Data Preprocessing',
          'Model Training & Evaluation'
        ];
        break;
      case 'web':
        baseDetails.concepts = [
          'Frontend Frameworks',
          'Backend APIs',
          'Database Design',
          'Authentication & Authorization',
          'Responsive Design',
          'Performance Optimization'
        ];
        break;
      case 'mobile':
        baseDetails.concepts = [
          'Cross-platform Development',
          'Native APIs',
          'Mobile UI/UX Patterns',
          'Offline Storage',
          'Push Notifications',
          'App Store Deployment'
        ];
        break;
      case 'security':
        baseDetails.concepts = [
          'Vulnerability Assessment',
          'Penetration Testing',
          'Encryption Techniques',
          'Network Security',
          'Security Protocols',
          'Threat Modeling'
        ];
        break;
      default:
        baseDetails.concepts = [
          'Software Architecture',
          'Design Patterns',
          'Code Quality',
          'Testing Strategies',
          'DevOps Practices',
          'Documentation'
        ];
    }

    return baseDetails;
  };

  const projectDetails = getProjectDetails(project);

  const getStatusIcon = (status) => {
    switch (status) {
      case 'completed':
        return <CheckCircle className="h-4 w-4 text-green-500" />;
      case 'in-progress':
        return <div className="h-4 w-4 rounded-full bg-blue-500 animate-pulse" />;
      default:
        return <Circle className="h-4 w-4 text-gray-400" />;
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'completed':
        return 'text-green-600 bg-green-50 dark:bg-green-900/20';
      case 'in-progress':
        return 'text-blue-600 bg-blue-50 dark:bg-blue-900/20';
      default:
        return 'text-gray-600 bg-gray-50 dark:bg-gray-900/20';
    }
  };

  const getDifficultyColor = (difficulty) => {
    switch (difficulty) {
      case 'Beginner': return 'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200';
      case 'Intermediate': return 'bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200';
      case 'Advanced': return 'bg-orange-100 text-orange-800 dark:bg-orange-900 dark:text-orange-200';
      case 'Expert': return 'bg-red-100 text-red-800 dark:bg-red-900 dark:text-red-200';
      default: return 'bg-gray-100 text-gray-800 dark:bg-gray-900 dark:text-gray-200';
    }
  };

  const completedPhases = projectDetails.sdlcPhases.filter(phase => phase.status === 'completed').length;
  const progressPercentage = (completedPhases / projectDetails.sdlcPhases.length) * 100;

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      className="space-y-6"
    >
      {/* Project Header */}
      <Card className="bg-gradient-to-r from-primary/5 to-secondary/5 border-primary/20">
        <CardHeader>
          <div className="flex items-start justify-between">
            <div className="flex-1">
              <div className="flex items-center space-x-3 mb-2">
                <CardTitle className="text-2xl">{project.name}</CardTitle>
                <Button
                  variant="ghost"
                  size="sm"
                  onClick={() => setIsFavorited(!isFavorited)}
                  className="text-red-500 hover:text-red-600"
                >
                  <Heart className={`h-4 w-4 ${isFavorited ? 'fill-current' : ''}`} />
                </Button>
              </div>
              <CardDescription className="text-base mb-4">
                {project.description}
              </CardDescription>
              
              {/* Project Stats */}
              <div className="flex flex-wrap gap-4 text-sm">
                <div className="flex items-center space-x-2">
                  <Star className="h-4 w-4 text-yellow-500 fill-current" />
                  <span>{project.popularity} rating</span>
                </div>
                <div className="flex items-center space-x-2">
                  <Clock className="h-4 w-4 text-blue-500" />
                  <span>{project.estimatedTime}</span>
                </div>
                <Badge className={getDifficultyColor(project.difficulty)}>
                  {project.difficulty}
                </Badge>
              </div>
            </div>
            
            {/* Action Buttons */}
            <div className="flex space-x-2">
              <Button variant="outline" size="sm">
                <Share className="h-4 w-4 mr-2" />
                Share
              </Button>
              <Button variant="outline" size="sm">
                <Download className="h-4 w-4 mr-2" />
                Export
              </Button>
              <Button onClick={onViewSDLC}>
                <GitBranch className="h-4 w-4 mr-2" />
                View SDLC
              </Button>
            </div>
          </div>
        </CardHeader>
      </Card>

      {/* Progress Overview */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <Zap className="h-5 w-5 text-primary" />
            <span>Project Progress</span>
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium">Overall Progress</span>
              <span className="text-sm text-muted-foreground">{completedPhases}/{projectDetails.sdlcPhases.length} phases completed</span>
            </div>
            <Progress value={progressPercentage} className="h-2" />
            <div className="grid grid-cols-2 md:grid-cols-3 gap-4 mt-4">
              {projectDetails.sdlcPhases.map((phase, index) => (
                <div key={index} className="flex items-center space-x-2">
                  {getStatusIcon(phase.status)}
                  <span className="text-sm">{phase.name}</span>
                </div>
              ))}
            </div>

            {/* Show Create Diagrams button when all phases are complete */}
            {completedPhases === projectDetails.sdlcPhases.length && (
              <motion.div
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ duration: 0.3 }}
                className="pt-4"
              >
                <Alert className="bg-green-50 border-green-200">
                  <CheckCircle2 className="h-4 w-4 text-green-600" />
                  <AlertDescription className="flex items-center justify-between">
                    <span className="text-green-800 font-medium">
                      🎉 All SDLC phases completed! Ready to generate project diagrams.
                    </span>
                    <Button
                      onClick={() => {
                        // Switch to diagrams tab
                        const diagramsTab = document.querySelector('[value="diagrams"]');
                        if (diagramsTab) {
                          diagramsTab.click();
                          // Scroll to diagrams section
                          setTimeout(() => {
                            const diagramsSection = document.querySelector('[value="diagrams"]').closest('.space-y-4');
                            if (diagramsSection) {
                              diagramsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
                            }
                          }, 100);
                        }
                      }}
                      className="ml-4"
                      size="sm"
                    >
                      <FileImage className="h-4 w-4 mr-2" />
                      Create Diagrams
                    </Button>
                  </AlertDescription>
                </Alert>
              </motion.div>
            )}
          </div>
        </CardContent>
      </Card>

      {/* Detailed Tabs */}
      <Tabs defaultValue="overview" className="space-y-4">
        <TabsList className="grid w-full grid-cols-5">
          <TabsTrigger value="overview">Overview</TabsTrigger>
          <TabsTrigger value="concepts">Concepts</TabsTrigger>
          <TabsTrigger value="phases">SDLC Phases</TabsTrigger>
          <TabsTrigger value="diagrams">
            <FileImage className="h-4 w-4 mr-2" />
            Diagrams
          </TabsTrigger>
          <TabsTrigger value="resources">Resources</TabsTrigger>
        </TabsList>

        {/* Overview Tab */}
        <TabsContent value="overview" className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center space-x-2">
                <BookOpen className="h-5 w-5" />
                <span>Project Overview</span>
              </CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <h4 className="font-semibold mb-2">Description</h4>
                <p className="text-muted-foreground">{projectDetails.overview}</p>
              </div>
              
              <div>
                <h4 className="font-semibold mb-2">Key Objectives</h4>
                <ul className="space-y-2">
                  {projectDetails.objectives.map((objective, index) => (
                    <li key={index} className="flex items-start space-x-2">
                      <CheckCircle className="h-4 w-4 text-green-500 mt-0.5 flex-shrink-0" />
                      <span className="text-sm">{objective}</span>
                    </li>
                  ))}
                </ul>
              </div>
              
              <div>
                <h4 className="font-semibold mb-2">Technologies</h4>
                <div className="flex flex-wrap gap-2">
                  {projectDetails.technologies.map((tech) => (
                    <Badge key={tech} variant="secondary">
                      {tech}
                    </Badge>
                  ))}
                </div>
              </div>
            </CardContent>
          </Card>
        </TabsContent>

        {/* Concepts Tab */}
        <TabsContent value="concepts" className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center space-x-2">
                <Lightbulb className="h-5 w-5" />
                <span>Key Concepts</span>
              </CardTitle>
              <CardDescription>
                Important concepts and technologies you'll learn in this project
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {projectDetails.concepts.map((concept, index) => (
                  <motion.div
                    key={concept}
                    initial={{ opacity: 0, x: -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: index * 0.1 }}
                    className="flex items-center space-x-3 p-3 rounded-lg border border-border hover:bg-accent/50 transition-colors"
                  >
                    <div className="w-8 h-8 bg-primary/10 rounded-full flex items-center justify-center">
                      <Code className="h-4 w-4 text-primary" />
                    </div>
                    <span className="font-medium">{concept}</span>
                  </motion.div>
                ))}
              </div>
            </CardContent>
          </Card>
        </TabsContent>

        {/* SDLC Phases Tab */}
        <TabsContent value="phases" className="space-y-4">
          <div className="grid gap-4">
            {projectDetails.sdlcPhases.map((phase, index) => (
              <Card key={index} className={`border-l-4 ${
                phase.status === 'completed' ? 'border-l-green-500' :
                phase.status === 'in-progress' ? 'border-l-blue-500' : 'border-l-gray-300'
              }`}>
                <CardHeader className="pb-3">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center space-x-3">
                      {getStatusIcon(phase.status)}
                      <div>
                        <CardTitle className="text-lg">{phase.name}</CardTitle>
                        <CardDescription>{phase.description}</CardDescription>
                      </div>
                    </div>
                    <div className="text-right">
                      <Badge className={getStatusColor(phase.status)}>
                        {phase.status.replace('-', ' ')}
                      </Badge>
                      <p className="text-sm text-muted-foreground mt-1">{phase.duration}</p>
                    </div>
                  </div>
                </CardHeader>
                <CardContent>
                  <div>
                    <h5 className="font-medium mb-2">Key Tasks:</h5>
                    <ul className="grid grid-cols-1 md:grid-cols-2 gap-1">
                      {phase.tasks.map((task, taskIndex) => (
                        <li key={taskIndex} className="flex items-center space-x-2 text-sm">
                          <div className="w-1.5 h-1.5 bg-primary rounded-full" />
                          <span>{task}</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </TabsContent>

        {/* Diagrams Tab */}
        <TabsContent value="diagrams" className="space-y-4">
          <DiagramGeneration
            initialProjectId={project.id}
            initialProjectName={project.name}
            useDatabase={true}  // Use MongoDB database for projects
            onDiagramsGenerated={(results) => {
              console.log('Diagrams generated:', results);
            }}
          />
        </TabsContent>

        {/* Resources Tab */}
        <TabsContent value="resources" className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <Card>
              <CardHeader>
                <CardTitle className="text-lg">Documentation</CardTitle>
              </CardHeader>
              <CardContent className="space-y-2">
                <Button variant="ghost" className="w-full justify-start">
                  <BookOpen className="h-4 w-4 mr-2" />
                  Project Requirements Document
                </Button>
                <Button variant="ghost" className="w-full justify-start">
                  <Code className="h-4 w-4 mr-2" />
                  Technical Specifications
                </Button>
                <Button variant="ghost" className="w-full justify-start">
                  <Database className="h-4 w-4 mr-2" />
                  Database Schema
                </Button>
              </CardContent>
            </Card>
            
            <Card>
              <CardHeader>
                <CardTitle className="text-lg">Learning Resources</CardTitle>
              </CardHeader>
              <CardContent className="space-y-2">
                <Button variant="ghost" className="w-full justify-start">
                  <Globe className="h-4 w-4 mr-2" />
                  Online Tutorials
                </Button>
                <Button variant="ghost" className="w-full justify-start">
                  <BookOpen className="h-4 w-4 mr-2" />
                  Reference Materials
                </Button>
                <Button variant="ghost" className="w-full justify-start">
                  <Users className="h-4 w-4 mr-2" />
                  Community Forums
                </Button>
              </CardContent>
            </Card>
          </div>
        </TabsContent>
      </Tabs>

      {/* Action Footer */}
      <Card className="bg-gradient-to-r from-primary/5 to-secondary/5">
        <CardContent className="pt-6">
          <div className="flex items-center justify-between">
            <div>
              <h3 className="font-semibold mb-1">Ready to start this project?</h3>
              <p className="text-sm text-muted-foreground">
                View the complete SDLC timeline and start your development journey.
              </p>
            </div>
            <Button onClick={onViewSDLC} size="lg">
              Start Project
              <ArrowRight className="h-4 w-4 ml-2" />
            </Button>
          </div>
        </CardContent>
      </Card>
    </motion.div>
  );
};

export default ProjectDetails;

