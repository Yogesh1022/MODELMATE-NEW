import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Progress } from '@/components/ui/progress';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { 
  CheckCircle, 
  Circle, 
  Clock, 
  Users, 
  FileText, 
  Code, 
  TestTube, 
  Rocket, 
  Wrench,
  ArrowRight,
  Play,
  Pause,
  RotateCcw,
  Calendar,
  Target,
  AlertCircle,
  TrendingUp,
  FileImage
} from 'lucide-react';

const SDLCTimeline = ({ project, onViewDiagrams }) => {
  const [activePhase, setActivePhase] = useState(0);
  const [selectedPhase, setSelectedPhase] = useState(null);
  const [isAnimating, setIsAnimating] = useState(false);

  // SDLC phases with detailed information
  const sdlcPhases = [
    {
      id: 'requirements',
      name: 'Requirements Analysis',
      icon: FileText,
      color: 'bg-blue-500',
      description: 'Gather and analyze project requirements from stakeholders',
      duration: '1-2 weeks',
      status: 'completed',
      progress: 100,
      deliverables: [
        'Requirements Document',
        'User Stories',
        'Acceptance Criteria',
        'Stakeholder Analysis'
      ],
      activities: [
        'Stakeholder interviews and workshops',
        'Business process analysis',
        'Functional requirements gathering',
        'Non-functional requirements definition',
        'Requirements validation and approval'
      ],
      tools: ['Jira', 'Confluence', 'Miro', 'Microsoft Visio'],
      risks: [
        'Unclear or changing requirements',
        'Stakeholder availability',
        'Scope creep'
      ]
    },
    {
      id: 'design',
      name: 'System Design',
      icon: Code,
      color: 'bg-purple-500',
      description: 'Design system architecture and technical specifications',
      duration: '2-3 weeks',
      status: 'in-progress',
      progress: 65,
      deliverables: [
        'System Architecture',
        'Database Design',
        'API Specifications',
        'UI/UX Mockups'
      ],
      activities: [
        'High-level architecture design',
        'Database schema design',
        'API endpoint specification',
        'User interface design',
        'Security architecture planning'
      ],
      tools: ['Figma', 'Draw.io', 'Postman', 'Lucidchart'],
      risks: [
        'Over-engineering',
        'Technology selection issues',
        'Scalability concerns'
      ]
    },
    {
      id: 'implementation',
      name: 'Implementation',
      icon: Code,
      color: 'bg-green-500',
      description: 'Code development and system implementation',
      duration: '4-8 weeks',
      status: 'pending',
      progress: 0,
      deliverables: [
        'Source Code',
        'Code Documentation',
        'Build Scripts',
        'Integration Components'
      ],
      activities: [
        'Frontend development',
        'Backend API development',
        'Database implementation',
        'Third-party integrations',
        'Code reviews and refactoring'
      ],
      tools: ['VS Code', 'Git', 'Docker', 'Jenkins'],
      risks: [
        'Code quality issues',
        'Integration challenges',
        'Performance bottlenecks'
      ]
    },
    {
      id: 'testing',
      name: 'Testing',
      icon: TestTube,
      color: 'bg-orange-500',
      description: 'Quality assurance and comprehensive testing',
      duration: '2-3 weeks',
      status: 'pending',
      progress: 0,
      deliverables: [
        'Test Plans',
        'Test Cases',
        'Test Reports',
        'Bug Reports'
      ],
      activities: [
        'Unit testing',
        'Integration testing',
        'System testing',
        'User acceptance testing',
        'Performance testing'
      ],
      tools: ['Jest', 'Selenium', 'Postman', 'JMeter'],
      risks: [
        'Insufficient test coverage',
        'Late bug discovery',
        'Performance issues'
      ]
    },
    {
      id: 'deployment',
      name: 'Deployment',
      icon: Rocket,
      color: 'bg-red-500',
      description: 'Production deployment and system launch',
      duration: '1-2 weeks',
      status: 'pending',
      progress: 0,
      deliverables: [
        'Deployment Guide',
        'Production Environment',
        'Monitoring Setup',
        'Backup Strategy'
      ],
      activities: [
        'Environment preparation',
        'Deployment automation',
        'Monitoring and logging setup',
        'Security configuration',
        'Go-live activities'
      ],
      tools: ['AWS', 'Kubernetes', 'Terraform', 'Prometheus'],
      risks: [
        'Deployment failures',
        'Environment issues',
        'Rollback scenarios'
      ]
    },
    {
      id: 'maintenance',
      name: 'Maintenance',
      icon: Wrench,
      color: 'bg-gray-500',
      description: 'Ongoing support, updates, and enhancements',
      duration: 'Ongoing',
      status: 'pending',
      progress: 0,
      deliverables: [
        'Support Documentation',
        'Maintenance Plan',
        'Update Procedures',
        'Performance Reports'
      ],
      activities: [
        'Bug fixes and patches',
        'Feature enhancements',
        'Performance optimization',
        'Security updates',
        'User support'
      ],
      tools: ['Monitoring Tools', 'Ticketing System', 'Analytics'],
      risks: [
        'Technical debt accumulation',
        'Resource constraints',
        'Changing requirements'
      ]
    }
  ];

  // Auto-advance animation
  useEffect(() => {
    if (isAnimating) {
      const interval = setInterval(() => {
        setActivePhase((prev) => (prev + 1) % sdlcPhases.length);
      }, 3000);
      return () => clearInterval(interval);
    }
  }, [isAnimating, sdlcPhases.length]);

  const getStatusIcon = (status) => {
    switch (status) {
      case 'completed':
        return <CheckCircle className="h-5 w-5 text-green-500" />;
      case 'in-progress':
        return <div className="h-5 w-5 rounded-full bg-blue-500 animate-pulse" />;
      default:
        return <Circle className="h-5 w-5 text-gray-400" />;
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

  const overallProgress = sdlcPhases.reduce((sum, phase) => sum + phase.progress, 0) / sdlcPhases.length;

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="bg-gradient-to-r from-primary/5 to-secondary/5 border-primary/20">
        <CardHeader>
          <div className="flex items-center justify-between">
            <div>
              <CardTitle className="text-2xl mb-2">SDLC Timeline</CardTitle>
              <CardDescription className="text-base">
                {project.name} - Software Development Life Cycle
              </CardDescription>
            </div>
            <div className="flex items-center space-x-2">
              <Button
                variant="outline"
                size="sm"
                onClick={() => setIsAnimating(!isAnimating)}
              >
                {isAnimating ? <Pause className="h-4 w-4" /> : <Play className="h-4 w-4" />}
                {isAnimating ? 'Pause' : 'Auto Play'}
              </Button>
              <Button
                variant="outline"
                size="sm"
                onClick={() => setActivePhase(0)}
              >
                <RotateCcw className="h-4 w-4" />
                Reset
              </Button>
            </div>
          </div>
        </CardHeader>
      </Card>

      {/* Overall Progress */}
      <Card>
        <CardContent className="pt-6">
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-lg font-semibold">Overall Progress</h3>
              <span className="text-2xl font-bold text-primary">{Math.round(overallProgress)}%</span>
            </div>
            <Progress value={overallProgress} className="h-3" />
            <div className="grid grid-cols-3 gap-4 text-sm">
              <div className="text-center">
                <p className="font-medium text-green-600">
                  {sdlcPhases.filter(p => p.status === 'completed').length}
                </p>
                <p className="text-muted-foreground">Completed</p>
              </div>
              <div className="text-center">
                <p className="font-medium text-blue-600">
                  {sdlcPhases.filter(p => p.status === 'in-progress').length}
                </p>
                <p className="text-muted-foreground">In Progress</p>
              </div>
              <div className="text-center">
                <p className="font-medium text-gray-600">
                  {sdlcPhases.filter(p => p.status === 'pending').length}
                </p>
                <p className="text-muted-foreground">Pending</p>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Circular Timeline Visualization */}
      <Card>
        <CardHeader>
          <CardTitle>Interactive SDLC Phases</CardTitle>
          <CardDescription>Click on any phase to view detailed information</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="relative w-full max-w-2xl mx-auto">
            {/* Circular Timeline */}
            <div className="relative w-96 h-96 mx-auto">
              <svg className="w-full h-full" viewBox="0 0 400 400">
                {/* Background Circle */}
                <circle
                  cx="200"
                  cy="200"
                  r="150"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="2"
                  className="text-border"
                />
                
                {/* Phase Circles */}
                {sdlcPhases.map((phase, index) => {
                  const angle = (index * 360) / sdlcPhases.length - 90;
                  const radian = (angle * Math.PI) / 180;
                  const x = 200 + 150 * Math.cos(radian);
                  const y = 200 + 150 * Math.sin(radian);
                  const IconComponent = phase.icon;
                  
                  return (
                    <motion.g
                      key={phase.id}
                      initial={{ scale: 0 }}
                      animate={{ scale: 1 }}
                      transition={{ delay: index * 0.1 }}
                    >
                      {/* Connection Line */}
                      <line
                        x1="200"
                        y1="200"
                        x2={x}
                        y2={y}
                        stroke="currentColor"
                        strokeWidth="1"
                        className="text-border"
                      />
                      
                      {/* Phase Circle */}
                      <motion.circle
                        cx={x}
                        cy={y}
                        r={activePhase === index ? "25" : "20"}
                        className={`cursor-pointer transition-all ${phase.color.replace('bg-', 'fill-')} ${
                          activePhase === index ? 'opacity-100' : 'opacity-70'
                        }`}
                        onClick={() => {
                          setActivePhase(index);
                          setSelectedPhase(phase);
                        }}
                        whileHover={{ scale: 1.1 }}
                        whileTap={{ scale: 0.95 }}
                      />
                      
                      {/* Phase Icon */}
                      <foreignObject
                        x={x - 10}
                        y={y - 10}
                        width="20"
                        height="20"
                        className="pointer-events-none"
                      >
                        <IconComponent className="w-5 h-5 text-white" />
                      </foreignObject>
                      
                      {/* Phase Label */}
                      <text
                        x={x}
                        y={y + 40}
                        textAnchor="middle"
                        className="text-xs font-medium fill-current"
                      >
                        {phase.name}
                      </text>
                    </motion.g>
                  );
                })}
                
                {/* Center Project Info */}
                <foreignObject x="120" y="180" width="160" height="40">
                  <div className="text-center">
                    <p className="text-sm font-semibold">{project.name}</p>
                    <p className="text-xs text-muted-foreground">SDLC Progress</p>
                  </div>
                </foreignObject>
              </svg>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Phase Details */}
      <AnimatePresence mode="wait">
        {(selectedPhase || sdlcPhases[activePhase]) && (
          <motion.div
            key={selectedPhase?.id || sdlcPhases[activePhase].id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -20 }}
            transition={{ duration: 0.3 }}
          >
            <Card className="border-2 border-primary/20">
              <CardHeader>
                <div className="flex items-center justify-between">
                  <div className="flex items-center space-x-3">
                    {React.createElement((selectedPhase || sdlcPhases[activePhase]).icon, {
                      className: "h-6 w-6 text-primary"
                    })}
                    <div>
                      <CardTitle className="text-xl">
                        {(selectedPhase || sdlcPhases[activePhase]).name}
                      </CardTitle>
                      <CardDescription>
                        {(selectedPhase || sdlcPhases[activePhase]).description}
                      </CardDescription>
                    </div>
                  </div>
                  <div className="text-right">
                    <Badge className={getStatusColor((selectedPhase || sdlcPhases[activePhase]).status)}>
                      {(selectedPhase || sdlcPhases[activePhase]).status.replace('-', ' ')}
                    </Badge>
                    <p className="text-sm text-muted-foreground mt-1">
                      {(selectedPhase || sdlcPhases[activePhase]).duration}
                    </p>
                  </div>
                </div>
                
                {/* Progress Bar */}
                <div className="mt-4">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-sm font-medium">Progress</span>
                    <span className="text-sm text-muted-foreground">
                      {(selectedPhase || sdlcPhases[activePhase]).progress}%
                    </span>
                  </div>
                  <Progress value={(selectedPhase || sdlcPhases[activePhase]).progress} className="h-2" />
                </div>
              </CardHeader>
              
              <CardContent>
                <Tabs defaultValue="activities" className="space-y-4">
                  <TabsList className="grid w-full grid-cols-4">
                    <TabsTrigger value="activities">Activities</TabsTrigger>
                    <TabsTrigger value="deliverables">Deliverables</TabsTrigger>
                    <TabsTrigger value="tools">Tools</TabsTrigger>
                    <TabsTrigger value="risks">Risks</TabsTrigger>
                  </TabsList>
                  
                  <TabsContent value="activities">
                    <div className="space-y-3">
                      <h4 className="font-semibold flex items-center space-x-2">
                        <Target className="h-4 w-4" />
                        <span>Key Activities</span>
                      </h4>
                      <ul className="space-y-2">
                        {(selectedPhase || sdlcPhases[activePhase]).activities.map((activity, index) => (
                          <motion.li
                            key={index}
                            initial={{ opacity: 0, x: -20 }}
                            animate={{ opacity: 1, x: 0 }}
                            transition={{ delay: index * 0.1 }}
                            className="flex items-start space-x-2"
                          >
                            <CheckCircle className="h-4 w-4 text-green-500 mt-0.5 flex-shrink-0" />
                            <span className="text-sm">{activity}</span>
                          </motion.li>
                        ))}
                      </ul>
                    </div>
                  </TabsContent>
                  
                  <TabsContent value="deliverables">
                    <div className="space-y-3">
                      <h4 className="font-semibold flex items-center space-x-2">
                        <FileText className="h-4 w-4" />
                        <span>Deliverables</span>
                      </h4>
                      <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                        {(selectedPhase || sdlcPhases[activePhase]).deliverables.map((deliverable, index) => (
                          <motion.div
                            key={index}
                            initial={{ opacity: 0, scale: 0.9 }}
                            animate={{ opacity: 1, scale: 1 }}
                            transition={{ delay: index * 0.1 }}
                            className="p-3 border border-border rounded-lg hover:bg-accent/50 transition-colors"
                          >
                            <span className="text-sm font-medium">{deliverable}</span>
                          </motion.div>
                        ))}
                      </div>
                    </div>
                  </TabsContent>
                  
                  <TabsContent value="tools">
                    <div className="space-y-3">
                      <h4 className="font-semibold flex items-center space-x-2">
                        <Wrench className="h-4 w-4" />
                        <span>Recommended Tools</span>
                      </h4>
                      <div className="flex flex-wrap gap-2">
                        {(selectedPhase || sdlcPhases[activePhase]).tools.map((tool, index) => (
                          <motion.div
                            key={index}
                            initial={{ opacity: 0, y: 10 }}
                            animate={{ opacity: 1, y: 0 }}
                            transition={{ delay: index * 0.1 }}
                          >
                            <Badge variant="outline" className="text-sm">
                              {tool}
                            </Badge>
                          </motion.div>
                        ))}
                      </div>
                    </div>
                  </TabsContent>
                  
                  <TabsContent value="risks">
                    <div className="space-y-3">
                      <h4 className="font-semibold flex items-center space-x-2">
                        <AlertCircle className="h-4 w-4" />
                        <span>Potential Risks</span>
                      </h4>
                      <ul className="space-y-2">
                        {(selectedPhase || sdlcPhases[activePhase]).risks.map((risk, index) => (
                          <motion.li
                            key={index}
                            initial={{ opacity: 0, x: -20 }}
                            animate={{ opacity: 1, x: 0 }}
                            transition={{ delay: index * 0.1 }}
                            className="flex items-start space-x-2"
                          >
                            <AlertCircle className="h-4 w-4 text-orange-500 mt-0.5 flex-shrink-0" />
                            <span className="text-sm">{risk}</span>
                          </motion.li>
                        ))}
                      </ul>
                    </div>
                  </TabsContent>
                </Tabs>
              </CardContent>
            </Card>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Phase Navigation */}
      <Card>
        <CardContent className="pt-6">
          <div className="flex items-center justify-between">
            <Button
              variant="outline"
              onClick={() => setActivePhase(Math.max(0, activePhase - 1))}
              disabled={activePhase === 0}
            >
              Previous Phase
            </Button>
            
            <div className="flex space-x-2">
              {sdlcPhases.map((_, index) => (
                <button
                  key={index}
                  onClick={() => setActivePhase(index)}
                  className={`w-3 h-3 rounded-full transition-colors ${
                    index === activePhase ? 'bg-primary' : 'bg-gray-300'
                  }`}
                />
              ))}
            </div>
            
            {/* Show "Generate Diagrams" button on last phase, otherwise "Next Phase" */}
            {activePhase === sdlcPhases.length - 1 ? (
              <Button
                variant="default"
                className="bg-gradient-to-r from-primary to-primary/80 hover:from-primary/90 hover:to-primary/70"
                onClick={() => {
                  if (onViewDiagrams) {
                    onViewDiagrams();
                  }
                }}
              >
                <FileImage className="h-4 w-4 mr-2" />
                Generate Diagrams
              </Button>
            ) : (
              <Button
                variant="outline"
                onClick={() => setActivePhase(Math.min(sdlcPhases.length - 1, activePhase + 1))}
                disabled={activePhase === sdlcPhases.length - 1}
              >
                Next Phase
                <ArrowRight className="h-4 w-4 ml-2" />
              </Button>
            )}
          </div>
        </CardContent>
      </Card>
    </div>
  );
};

export default SDLCTimeline;

