import React, { useState, useCallback, useMemo } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import ReactFlow, {
  MiniMap,
  Controls,
  Background,
  useNodesState,
  useEdgesState,
  addEdge,
  MarkerType,
  Panel
} from 'reactflow';
import 'reactflow/dist/style.css';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { 
  Download, 
  Share, 
  RotateCcw, 
  ZoomIn, 
  ZoomOut, 
  Move, 
  Square, 
  Circle, 
  Diamond,
  Database,
  Users,
  GitBranch,
  Workflow,
  FileText,
  Settings,
  Eye,
  Edit3
} from 'lucide-react';

// Custom Node Components
const ClassNode = ({ data }) => (
  <div className="bg-white dark:bg-gray-800 border-2 border-blue-500 rounded-lg shadow-lg min-w-48">
    <div className="bg-blue-500 text-white px-3 py-2 rounded-t-lg">
      <h3 className="font-bold text-sm">{data.label}</h3>
    </div>
    <div className="p-3 space-y-2">
      {data.attributes && (
        <div>
          <h4 className="text-xs font-semibold text-gray-600 dark:text-gray-300 mb-1">Attributes</h4>
          {data.attributes.map((attr, index) => (
            <div key={index} className="text-xs text-gray-700 dark:text-gray-200">
              {attr}
            </div>
          ))}
        </div>
      )}
      {data.methods && (
        <div>
          <h4 className="text-xs font-semibold text-gray-600 dark:text-gray-300 mb-1">Methods</h4>
          {data.methods.map((method, index) => (
            <div key={index} className="text-xs text-gray-700 dark:text-gray-200">
              {method}
            </div>
          ))}
        </div>
      )}
    </div>
  </div>
);

const DatabaseNode = ({ data }) => (
  <div className="bg-white dark:bg-gray-800 border-2 border-green-500 rounded-lg shadow-lg min-w-40">
    <div className="bg-green-500 text-white px-3 py-2 rounded-t-lg flex items-center space-x-2">
      <Database className="h-4 w-4" />
      <h3 className="font-bold text-sm">{data.label}</h3>
    </div>
    <div className="p-3">
      {data.fields && data.fields.map((field, index) => (
        <div key={index} className="text-xs text-gray-700 dark:text-gray-200 mb-1">
          <span className={field.isPrimary ? 'font-bold text-yellow-600' : ''}>{field.name}</span>
          <span className="text-gray-500 ml-2">{field.type}</span>
        </div>
      ))}
    </div>
  </div>
);

const ActorNode = ({ data }) => (
  <div className="bg-white dark:bg-gray-800 border-2 border-purple-500 rounded-lg shadow-lg p-4 text-center min-w-24">
    <Users className="h-8 w-8 mx-auto mb-2 text-purple-500" />
    <div className="text-sm font-semibold text-gray-700 dark:text-gray-200">{data.label}</div>
  </div>
);

const ProcessNode = ({ data }) => (
  <div className="bg-white dark:bg-gray-800 border-2 border-orange-500 rounded-lg shadow-lg p-3 min-w-32">
    <div className="text-sm font-semibold text-gray-700 dark:text-gray-200 text-center">
      {data.label}
    </div>
    {data.description && (
      <div className="text-xs text-gray-500 mt-1 text-center">{data.description}</div>
    )}
  </div>
);

const DecisionNode = ({ data }) => (
  <div className="bg-yellow-100 dark:bg-yellow-900 border-2 border-yellow-500 transform rotate-45 w-16 h-16 flex items-center justify-center shadow-lg">
    <div className="transform -rotate-45 text-xs font-semibold text-center text-yellow-800 dark:text-yellow-200">
      {data.label}
    </div>
  </div>
);

// Node types mapping
const nodeTypes = {
  class: ClassNode,
  database: DatabaseNode,
  actor: ActorNode,
  process: ProcessNode,
  decision: DecisionNode,
};

const DiagramViewer = ({ project }) => {
  const [diagramType, setDiagramType] = useState('class');
  const [isEditing, setIsEditing] = useState(false);
  const [selectedDiagram, setSelectedDiagram] = useState(null);

  // Sample diagram data for different types
  const diagramTemplates = {
    class: {
      name: 'Class Diagram',
      description: 'Object-oriented design structure',
      nodes: [
        {
          id: '1',
          type: 'class',
          position: { x: 100, y: 100 },
          data: {
            label: 'User',
            attributes: ['- id: int', '- username: string', '- email: string'],
            methods: ['+ login()', '+ logout()', '+ updateProfile()']
          }
        },
        {
          id: '2',
          type: 'class',
          position: { x: 400, y: 100 },
          data: {
            label: 'Project',
            attributes: ['- id: int', '- name: string', '- description: string'],
            methods: ['+ create()', '+ update()', '+ delete()']
          }
        },
        {
          id: '3',
          type: 'class',
          position: { x: 250, y: 300 },
          data: {
            label: 'Task',
            attributes: ['- id: int', '- title: string', '- status: string'],
            methods: ['+ complete()', '+ assign()', '+ updateStatus()']
          }
        }
      ],
      edges: [
        {
          id: 'e1-2',
          source: '1',
          target: '2',
          type: 'smoothstep',
          label: 'owns',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e2-3',
          source: '2',
          target: '3',
          type: 'smoothstep',
          label: 'contains',
          markerEnd: { type: MarkerType.ArrowClosed }
        }
      ]
    },
    sequence: {
      name: 'Sequence Diagram',
      description: 'Interaction flow between objects',
      nodes: [
        {
          id: '1',
          type: 'actor',
          position: { x: 50, y: 50 },
          data: { label: 'User' }
        },
        {
          id: '2',
          type: 'process',
          position: { x: 200, y: 50 },
          data: { label: 'Frontend' }
        },
        {
          id: '3',
          type: 'process',
          position: { x: 350, y: 50 },
          data: { label: 'Backend API' }
        },
        {
          id: '4',
          type: 'database',
          position: { x: 500, y: 50 },
          data: { label: 'Database' }
        }
      ],
      edges: [
        {
          id: 'e1-2',
          source: '1',
          target: '2',
          type: 'straight',
          label: '1. Login Request',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e2-3',
          source: '2',
          target: '3',
          type: 'straight',
          label: '2. Validate Credentials',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e3-4',
          source: '3',
          target: '4',
          type: 'straight',
          label: '3. Query User',
          markerEnd: { type: MarkerType.ArrowClosed }
        }
      ]
    },
    flowchart: {
      name: 'Flowchart',
      description: 'Process flow and decision points',
      nodes: [
        {
          id: '1',
          type: 'process',
          position: { x: 250, y: 50 },
          data: { label: 'Start', description: 'Begin Process' }
        },
        {
          id: '2',
          type: 'process',
          position: { x: 250, y: 150 },
          data: { label: 'Input Data', description: 'Collect Requirements' }
        },
        {
          id: '3',
          type: 'decision',
          position: { x: 250, y: 250 },
          data: { label: 'Valid?' }
        },
        {
          id: '4',
          type: 'process',
          position: { x: 100, y: 350 },
          data: { label: 'Process Data', description: 'Execute Logic' }
        },
        {
          id: '5',
          type: 'process',
          position: { x: 400, y: 350 },
          data: { label: 'Show Error', description: 'Display Message' }
        },
        {
          id: '6',
          type: 'process',
          position: { x: 250, y: 450 },
          data: { label: 'End', description: 'Complete Process' }
        }
      ],
      edges: [
        {
          id: 'e1-2',
          source: '1',
          target: '2',
          type: 'smoothstep',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e2-3',
          source: '2',
          target: '3',
          type: 'smoothstep',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e3-4',
          source: '3',
          target: '4',
          type: 'smoothstep',
          label: 'Yes',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e3-5',
          source: '3',
          target: '5',
          type: 'smoothstep',
          label: 'No',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e4-6',
          source: '4',
          target: '6',
          type: 'smoothstep',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e5-2',
          source: '5',
          target: '2',
          type: 'smoothstep',
          label: 'Retry',
          markerEnd: { type: MarkerType.ArrowClosed }
        }
      ]
    },
    usecase: {
      name: 'Use Case Diagram',
      description: 'System functionality and user interactions',
      nodes: [
        {
          id: '1',
          type: 'actor',
          position: { x: 50, y: 200 },
          data: { label: 'User' }
        },
        {
          id: '2',
          type: 'actor',
          position: { x: 50, y: 350 },
          data: { label: 'Admin' }
        },
        {
          id: '3',
          type: 'process',
          position: { x: 250, y: 100 },
          data: { label: 'Login', description: 'User Authentication' }
        },
        {
          id: '4',
          type: 'process',
          position: { x: 250, y: 200 },
          data: { label: 'Create Project', description: 'Project Management' }
        },
        {
          id: '5',
          type: 'process',
          position: { x: 250, y: 300 },
          data: { label: 'Manage Users', description: 'User Administration' }
        },
        {
          id: '6',
          type: 'process',
          position: { x: 250, y: 400 },
          data: { label: 'View Reports', description: 'Analytics & Reporting' }
        }
      ],
      edges: [
        {
          id: 'e1-3',
          source: '1',
          target: '3',
          type: 'straight',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e1-4',
          source: '1',
          target: '4',
          type: 'straight',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e2-3',
          source: '2',
          target: '3',
          type: 'straight',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e2-5',
          source: '2',
          target: '5',
          type: 'straight',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e2-6',
          source: '2',
          target: '6',
          type: 'straight',
          markerEnd: { type: MarkerType.ArrowClosed }
        }
      ]
    },
    erd: {
      name: 'Entity Relationship Diagram',
      description: 'Database structure and relationships',
      nodes: [
        {
          id: '1',
          type: 'database',
          position: { x: 100, y: 100 },
          data: {
            label: 'Users',
            fields: [
              { name: 'user_id', type: 'INT', isPrimary: true },
              { name: 'username', type: 'VARCHAR(50)' },
              { name: 'email', type: 'VARCHAR(100)' },
              { name: 'created_at', type: 'TIMESTAMP' }
            ]
          }
        },
        {
          id: '2',
          type: 'database',
          position: { x: 400, y: 100 },
          data: {
            label: 'Projects',
            fields: [
              { name: 'project_id', type: 'INT', isPrimary: true },
              { name: 'name', type: 'VARCHAR(100)' },
              { name: 'description', type: 'TEXT' },
              { name: 'user_id', type: 'INT' },
              { name: 'created_at', type: 'TIMESTAMP' }
            ]
          }
        },
        {
          id: '3',
          type: 'database',
          position: { x: 250, y: 300 },
          data: {
            label: 'Tasks',
            fields: [
              { name: 'task_id', type: 'INT', isPrimary: true },
              { name: 'title', type: 'VARCHAR(200)' },
              { name: 'status', type: 'ENUM' },
              { name: 'project_id', type: 'INT' },
              { name: 'assigned_to', type: 'INT' }
            ]
          }
        }
      ],
      edges: [
        {
          id: 'e1-2',
          source: '1',
          target: '2',
          type: 'smoothstep',
          label: '1:N',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e2-3',
          source: '2',
          target: '3',
          type: 'smoothstep',
          label: '1:N',
          markerEnd: { type: MarkerType.ArrowClosed }
        },
        {
          id: 'e1-3',
          source: '1',
          target: '3',
          type: 'smoothstep',
          label: '1:N',
          markerEnd: { type: MarkerType.ArrowClosed }
        }
      ]
    }
  };

  const currentDiagram = diagramTemplates[diagramType];
  const [nodes, setNodes, onNodesChange] = useNodesState(currentDiagram.nodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(currentDiagram.edges);

  // Update diagram when type changes
  React.useEffect(() => {
    const diagram = diagramTemplates[diagramType];
    setNodes(diagram.nodes);
    setEdges(diagram.edges);
  }, [diagramType, setNodes, setEdges]);

  const onConnect = useCallback((params) => setEdges((eds) => addEdge(params, eds)), [setEdges]);

  const handleExport = () => {
    // Mock export functionality
    console.log('Exporting diagram...');
  };

  const handleShare = () => {
    // Mock share functionality
    console.log('Sharing diagram...');
  };

  const handleReset = () => {
    const diagram = diagramTemplates[diagramType];
    setNodes(diagram.nodes);
    setEdges(diagram.edges);
  };

  const diagramIcons = {
    class: Square,
    sequence: GitBranch,
    flowchart: Workflow,
    usecase: Users,
    erd: Database
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="bg-gradient-to-r from-primary/5 to-secondary/5 border-primary/20">
        <CardHeader>
          <div className="flex items-center justify-between">
            <div>
              <CardTitle className="text-2xl mb-2">Interactive Diagrams</CardTitle>
              <CardDescription className="text-base">
                {project.name} - Visual System Design & Architecture
              </CardDescription>
            </div>
            <div className="flex items-center space-x-2">
              <Button variant="outline" size="sm" onClick={handleExport}>
                <Download className="h-4 w-4 mr-2" />
                Export
              </Button>
              <Button variant="outline" size="sm" onClick={handleShare}>
                <Share className="h-4 w-4 mr-2" />
                Share
              </Button>
              <Button
                variant="outline"
                size="sm"
                onClick={() => setIsEditing(!isEditing)}
              >
                {isEditing ? <Eye className="h-4 w-4" /> : <Edit3 className="h-4 w-4" />}
                {isEditing ? 'View' : 'Edit'}
              </Button>
            </div>
          </div>
        </CardHeader>
      </Card>

      {/* Diagram Type Selector */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <Settings className="h-5 w-5" />
            <span>Diagram Types</span>
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-5 gap-3">
            {Object.entries(diagramTemplates).map(([key, diagram]) => {
              const IconComponent = diagramIcons[key];
              return (
                <motion.div
                  key={key}
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                >
                  <Card
                    className={`cursor-pointer transition-all duration-200 ${
                      diagramType === key
                        ? 'border-primary bg-primary/5'
                        : 'hover:border-primary/50'
                    }`}
                    onClick={() => setDiagramType(key)}
                  >
                    <CardContent className="p-4 text-center">
                      <IconComponent className={`h-6 w-6 mx-auto mb-2 ${
                        diagramType === key ? 'text-primary' : 'text-muted-foreground'
                      }`} />
                      <h3 className="font-semibold text-sm mb-1">{diagram.name}</h3>
                      <p className="text-xs text-muted-foreground line-clamp-2">
                        {diagram.description}
                      </p>
                    </CardContent>
                  </Card>
                </motion.div>
              );
            })}
          </div>
        </CardContent>
      </Card>

      {/* Diagram Viewer */}
      <Card className="h-[600px]">
        <CardHeader className="pb-3">
          <div className="flex items-center justify-between">
            <div>
              <CardTitle className="flex items-center space-x-2">
                {React.createElement(diagramIcons[diagramType], {
                  className: "h-5 w-5 text-primary"
                })}
                <span>{currentDiagram.name}</span>
              </CardTitle>
              <CardDescription>{currentDiagram.description}</CardDescription>
            </div>
            <div className="flex items-center space-x-2">
              <Badge variant={isEditing ? "default" : "secondary"}>
                {isEditing ? "Edit Mode" : "View Mode"}
              </Badge>
              <Button variant="outline" size="sm" onClick={handleReset}>
                <RotateCcw className="h-4 w-4" />
              </Button>
            </div>
          </div>
        </CardHeader>
        
        <CardContent className="p-0 h-[500px]">
          <ReactFlow
            nodes={nodes}
            edges={edges}
            onNodesChange={onNodesChange}
            onEdgesChange={onEdgesChange}
            onConnect={onConnect}
            nodeTypes={nodeTypes}
            fitView
            className="bg-gray-50 dark:bg-gray-900"
            nodesDraggable={isEditing}
            nodesConnectable={isEditing}
            elementsSelectable={isEditing}
          >
            <Controls />
            <MiniMap />
            <Background variant="dots" gap={12} size={1} />
            
            {/* Floating Panel */}
            <Panel position="top-left" className="bg-background border border-border rounded-lg p-2 shadow-lg">
              <div className="flex items-center space-x-2 text-sm">
                <div className="flex items-center space-x-1">
                  <div className="w-2 h-2 bg-green-500 rounded-full"></div>
                  <span>Nodes: {nodes.length}</span>
                </div>
                <div className="flex items-center space-x-1">
                  <div className="w-2 h-2 bg-blue-500 rounded-full"></div>
                  <span>Edges: {edges.length}</span>
                </div>
              </div>
            </Panel>
          </ReactFlow>
        </CardContent>
      </Card>

      {/* Diagram Information */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <Card>
          <CardHeader>
            <CardTitle className="text-lg">Diagram Elements</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              <div>
                <h4 className="font-semibold mb-2">Nodes ({nodes.length})</h4>
                <div className="space-y-1">
                  {nodes.map((node) => (
                    <div key={node.id} className="flex items-center space-x-2 text-sm">
                      <div className="w-3 h-3 bg-primary rounded-full"></div>
                      <span>{node.data.label}</span>
                      <Badge variant="outline" className="text-xs">{node.type}</Badge>
                    </div>
                  ))}
                </div>
              </div>
              
              <div>
                <h4 className="font-semibold mb-2">Connections ({edges.length})</h4>
                <div className="space-y-1">
                  {edges.map((edge) => (
                    <div key={edge.id} className="flex items-center space-x-2 text-sm">
                      <div className="w-3 h-3 bg-blue-500 rounded-full"></div>
                      <span>{edge.label || 'Connection'}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </CardContent>
        </Card>
        
        <Card>
          <CardHeader>
            <CardTitle className="text-lg">Diagram Controls</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              <div>
                <h4 className="font-semibold mb-2">Interaction Mode</h4>
                <div className="flex space-x-2">
                  <Button
                    variant={isEditing ? "default" : "outline"}
                    size="sm"
                    onClick={() => setIsEditing(true)}
                  >
                    <Edit3 className="h-4 w-4 mr-2" />
                    Edit
                  </Button>
                  <Button
                    variant={!isEditing ? "default" : "outline"}
                    size="sm"
                    onClick={() => setIsEditing(false)}
                  >
                    <Eye className="h-4 w-4 mr-2" />
                    View
                  </Button>
                </div>
              </div>
              
              <div>
                <h4 className="font-semibold mb-2">Actions</h4>
                <div className="space-y-2">
                  <Button variant="outline" size="sm" className="w-full justify-start" onClick={handleReset}>
                    <RotateCcw className="h-4 w-4 mr-2" />
                    Reset Diagram
                  </Button>
                  <Button variant="outline" size="sm" className="w-full justify-start" onClick={handleExport}>
                    <Download className="h-4 w-4 mr-2" />
                    Export as PNG
                  </Button>
                  <Button variant="outline" size="sm" className="w-full justify-start" onClick={handleShare}>
                    <Share className="h-4 w-4 mr-2" />
                    Share Diagram
                  </Button>
                </div>
              </div>
              
              {isEditing && (
                <div>
                  <h4 className="font-semibold mb-2">Edit Instructions</h4>
                  <ul className="text-sm text-muted-foreground space-y-1">
                    <li>• Drag nodes to reposition</li>
                    <li>• Click and drag from node edges to create connections</li>
                    <li>• Select elements to modify properties</li>
                    <li>• Use controls for zoom and pan</li>
                  </ul>
                </div>
              )}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
};

export default DiagramViewer;

