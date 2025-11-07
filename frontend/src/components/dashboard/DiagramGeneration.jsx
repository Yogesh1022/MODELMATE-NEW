import React, { useState, useEffect } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '../ui/card';
import { Button } from '../ui/button';
import { Badge } from '../ui/badge';
import { Alert, AlertDescription } from '../ui/alert';
import { Checkbox } from '../ui/checkbox';
import { Label } from '../ui/label';
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle } from '../ui/dialog';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '../ui/select';
import {
  generateComprehensiveDiagrams,
  generateSingleDiagram,
  listDatasetProjects,
  listDatabaseProjects,
  listProjectCategories,
  getAvailableDiagramTypes,
  getDiagramImageUrl,
} from '../../lib/diagramApi';
import LoadingSpinner from '../LoadingSpinner';
import DiagramViewer from './DiagramViewer';
import {
  FileImage,
  CheckCircle2,
  XCircle,
  Download,
  Eye,
  Loader2,
  AlertCircle,
  Edit3,
  Image as ImageIcon,
} from 'lucide-react';

const DiagramGeneration = ({ 
  initialProjectId = null, 
  initialProjectName = null,
  onDiagramsGenerated = null,
  useDatabase = false  // New prop: use MongoDB database instead of dataset
}) => {
  const [projects, setProjects] = useState([]);
  const [selectedProject, setSelectedProject] = useState(initialProjectId);
  const [projectName, setProjectName] = useState(initialProjectName);
  const [availableDiagramTypes, setAvailableDiagramTypes] = useState([]);
  const [selectedDiagramTypes, setSelectedDiagramTypes] = useState([]);
  const [loading, setLoading] = useState(false);
  const [loadingProjects, setLoadingProjects] = useState(false);
  const [generationResults, setGenerationResults] = useState(null);
  const [error, setError] = useState(null);
  const [useDataset, setUseDataset] = useState(!useDatabase);  // Inverse of useDatabase
  const [categories, setCategories] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState(null);
  const [editingDiagram, setEditingDiagram] = useState(null);
  const [showEditDialog, setShowEditDialog] = useState(false);
  const [generatingSingle, setGeneratingSingle] = useState(null);

  // Diagram type metadata
  const diagramMetadata = {
    class: {
      name: 'Class Diagram',
      description: 'Object-oriented system architecture',
      icon: '🏗️',
    },
    sequence: {
      name: 'Sequence Diagram',
      description: 'Time-ordered interactions',
      icon: '🔄',
    },
    usecase: {
      name: 'Use Case Diagram',
      description: 'User interactions and features',
      icon: '👤',
    },
    use_case: {
      name: 'Use Case Diagram',
      description: 'User interactions and features',
      icon: '👤',
    },
    er: {
      name: 'ER Diagram',
      description: 'Database schema',
      icon: '🗄️',
    },
    erd: {
      name: 'ER Diagram',
      description: 'Database schema',
      icon: '🗄️',
    },
    flowchart: {
      name: 'Flowchart Diagram',
      description: 'Process logic flow',
      icon: '📊',
    },
    workflow: {
      name: 'Workflow Diagram',
      description: 'Team collaboration',
      icon: '⚡',
    },
  };

  // Load projects and diagram types on mount
  useEffect(() => {
    loadInitialData();
  }, []);

  // Update useDataset when useDatabase prop changes
  useEffect(() => {
    setUseDataset(!useDatabase);
    console.log('DiagramGeneration: useDatabase prop changed to', useDatabase, '-> useDataset:', !useDatabase);
  }, [useDatabase]);

  // Set initial project if provided
  useEffect(() => {
    if (initialProjectId) {
      setSelectedProject(initialProjectId);
      setProjectName(initialProjectName);
      console.log('DiagramGeneration: Initial project set', { initialProjectId, initialProjectName });
    }
  }, [initialProjectId, initialProjectName]);

  const loadInitialData = async () => {
    await Promise.all([loadProjects(), loadDiagramTypes()]);
  };

  const loadProjects = async () => {
    setLoadingProjects(true);
    try {
      if (useDataset) {
        // Load from IoT dataset
        const data = await listDatasetProjects();
        setProjects(data.projects || []);
      } else {
        // Load from MongoDB database
        const data = await listDatabaseProjects(selectedCategory);
        setProjects(data.projects || []);
        
        // Also load categories if not loaded
        if (categories.length === 0) {
          try {
            const categoriesData = await listProjectCategories();
            setCategories(categoriesData.categories || []);
          } catch (err) {
            console.error('Failed to load categories:', err);
          }
        }
      }
    } catch (err) {
      console.error('Failed to load projects:', err);
      setError(`Failed to load projects from ${useDataset ? 'dataset' : 'database'}`);
    } finally {
      setLoadingProjects(false);
    }
  };

  const loadDiagramTypes = async () => {
    try {
      const data = await getAvailableDiagramTypes();
      const types = data.recommended || data.diagram_types || [];
      setAvailableDiagramTypes(types);
      // Select all by default
      setSelectedDiagramTypes(types);
    } catch (err) {
      console.error('Failed to load diagram types:', err);
    }
  };

  const handleProjectSelect = (projectId) => {
    setSelectedProject(projectId);
    const project = projects.find((p) => p.id === projectId);
    setProjectName(project?.name || '');
    setGenerationResults(null);
    setError(null);
  };

  const toggleDiagramType = (type) => {
    setSelectedDiagramTypes((prev) =>
      prev.includes(type)
        ? prev.filter((t) => t !== type)
        : [...prev, type]
    );
  };

  const handleSelectAll = () => {
    setSelectedDiagramTypes(availableDiagramTypes);
  };

  const handleDeselectAll = () => {
    setSelectedDiagramTypes([]);
  };

  const handleGenerateDiagrams = async () => {
    if (!selectedProject) {
      setError('Please select a project');
      return;
    }

    if (selectedDiagramTypes.length === 0) {
      setError('Please select at least one diagram type');
      return;
    }

    setLoading(true);
    setError(null);
    setGenerationResults(null);

    try {
      // Ensure we're using the project ID string, not an object
      const projectId = typeof selectedProject === 'object' ? selectedProject?.id : selectedProject;
      
      // Log for debugging
      console.log('Generating diagrams:', {
        projectId: projectId,
        projectIdType: typeof projectId,
        diagramTypes: selectedDiagramTypes,
        useDataset: useDataset,
        useDatabase: !useDataset
      });

      const results = await generateComprehensiveDiagrams(
        projectId,
        selectedDiagramTypes,
        useDataset  // false when useDatabase=true
      );

      setGenerationResults(results);

      // Call callback if provided
      if (onDiagramsGenerated) {
        onDiagramsGenerated(results);
      }
    } catch (err) {
      setError(err.message || 'Failed to generate diagrams');
    } finally {
      setLoading(false);
    }
  };

  const handleViewDiagram = (diagramType) => {
    const projectId = typeof selectedProject === 'object' ? selectedProject?.id : selectedProject;
    const url = getDiagramImageUrl(projectId, diagramType);
    window.open(url, '_blank');
  };

  const handleDownloadDiagram = async (diagramType) => {
    try {
      const projectId = typeof selectedProject === 'object' ? selectedProject?.id : selectedProject;
      const url = getDiagramImageUrl(projectId, diagramType);
      const response = await fetch(url);
      const blob = await response.blob();
      const downloadUrl = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = downloadUrl;
      link.download = `${projectId}_${diagramType}_diagram.png`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.URL.revokeObjectURL(downloadUrl);
    } catch (err) {
      console.error('Download failed:', err);
    }
  };

  const handleGenerateSingleDiagram = async (diagramType) => {
    if (!selectedProject) {
      setError('Please select a project first');
      return;
    }

    setGeneratingSingle(diagramType);
    setError(null);

    try {
      // Ensure we're using the project ID string, not an object
      const projectId = typeof selectedProject === 'object' ? selectedProject?.id : selectedProject;
      
      console.log('Generating single diagram:', {
        projectId: projectId,
        projectIdType: typeof projectId,
        diagramType: diagramType,
        useDataset: useDataset,
      });

      const result = await generateSingleDiagram(
        projectId,
        diagramType,
        useDataset
      );

      // Update generation results to include this diagram
      if (result.status === 'success') {
        setGenerationResults((prev) => {
          const newResults = prev || {
            project_id: selectedProject,
            project_name: projectName,
            diagrams: {},
            success_count: 0,
            total_count: 0,
          };

          return {
            ...newResults,
            diagrams: {
              ...newResults.diagrams,
              [diagramType]: result,
            },
            success_count: Object.values({
              ...newResults.diagrams,
              [diagramType]: result,
            }).filter((r) => r.status === 'success').length,
            total_count: Object.keys({
              ...newResults.diagrams,
              [diagramType]: result,
            }).length,
          };
        });

        // Add to selected types if not already there
        if (!selectedDiagramTypes.includes(diagramType)) {
          setSelectedDiagramTypes([...selectedDiagramTypes, diagramType]);
        }
      } else {
        setError(result.message || `Failed to generate ${diagramType} diagram`);
      }
    } catch (err) {
      setError(err.message || `Failed to generate ${diagramType} diagram`);
    } finally {
      setGeneratingSingle(null);
    }
  };

  const handleEditDiagram = (diagramType) => {
    setEditingDiagram(diagramType);
    setShowEditDialog(true);
  };

  return (
    <div className="space-y-6">
      {/* Edit Dialog */}
      <Dialog open={showEditDialog} onOpenChange={setShowEditDialog}>
        <DialogContent className="max-w-[95vw] max-h-[95vh] overflow-hidden">
          <DialogHeader>
            <DialogTitle>Edit {editingDiagram && diagramMetadata[editingDiagram]?.name}</DialogTitle>
            <DialogDescription>
              Make changes to your diagram. Changes are automatically saved.
            </DialogDescription>
          </DialogHeader>
          <div className="h-[80vh] overflow-auto">
            {editingDiagram && selectedProject && (
              <DiagramViewer
                project={{
                  id: typeof selectedProject === 'object' ? selectedProject?.id : selectedProject,
                  name: projectName || (typeof selectedProject === 'object' ? selectedProject?.name : selectedProject),
                }}
                initialDiagramType={editingDiagram}
                isEmbedded={true}
              />
            )}
          </div>
        </DialogContent>
      </Dialog>
      {/* Data Source Indicator */}
      <Alert className={useDataset ? "bg-blue-50 border-blue-200" : "bg-green-50 border-green-200"}>
        <AlertDescription className="flex items-center justify-between">
          <span className={useDataset ? "text-blue-800" : "text-green-800"}>
            <strong>Data Source:</strong> {useDataset ? '📁 IoT Dataset (25 projects)' : '💾 MongoDB Database (Your Projects)'}
          </span>
        </AlertDescription>
      </Alert>

      {/* Project Selection */}
      <Card>
        <CardHeader>
          <CardTitle>Generate UML Diagrams</CardTitle>
          <CardDescription>
            Generate comprehensive diagrams from your project data
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          {/* Project Selector */}
          {!initialProjectId && (
            <div className="space-y-2">
              <Label>Select Project</Label>
              <Select
                value={selectedProject || ''}
                onValueChange={handleProjectSelect}
                disabled={loadingProjects}
              >
                <SelectTrigger>
                  <SelectValue placeholder="Choose a project..." />
                </SelectTrigger>
                <SelectContent>
                  {projects.map((project) => (
                    <SelectItem key={project.id} value={project.id}>
                      {project.name} - {project.category}
                    </SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>
          )}

          {/* Selected Project Info */}
          {selectedProject && (
            <Alert>
              <AlertCircle className="h-4 w-4" />
              <AlertDescription>
                <strong>Selected:</strong> {projectName || selectedProject}
              </AlertDescription>
            </Alert>
          )}

          {/* Diagram Type Selection */}
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <Label>Diagram Types</Label>
              <div className="space-x-2">
                <Button
                  variant="ghost"
                  size="sm"
                  onClick={handleSelectAll}
                >
                  Select All
                </Button>
                <Button
                  variant="ghost"
                  size="sm"
                  onClick={handleDeselectAll}
                >
                  Deselect All
                </Button>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {availableDiagramTypes.map((type) => {
                const metadata = diagramMetadata[type] || {
                  name: type,
                  description: '',
                  icon: '📄',
                };

                const isGenerating = generatingSingle === type;
                const isGenerated = generationResults?.diagrams?.[type]?.status === 'success';

                return (
                  <div
                    key={type}
                    className={`relative flex items-start space-x-3 p-4 rounded-lg border transition-all ${
                      selectedDiagramTypes.includes(type)
                        ? 'bg-primary/5 border-primary'
                        : 'hover:bg-gray-50 border-gray-200'
                    } ${isGenerated ? 'bg-green-50 border-green-300' : ''}`}
                  >
                    {/* Checkbox for bulk selection */}
                    <Checkbox
                      checked={selectedDiagramTypes.includes(type)}
                      onCheckedChange={() => toggleDiagramType(type)}
                    />

                    {/* Diagram Info */}
                    <div className="flex-1">
                      <div className="flex items-center gap-2 mb-1">
                        <span className="text-xl">{metadata.icon}</span>
                        <span className="font-medium">{metadata.name}</span>
                        {isGenerated && (
                          <CheckCircle2 className="h-4 w-4 text-green-600" />
                        )}
                      </div>
                      <p className="text-sm text-gray-500 mb-3">
                        {metadata.description}
                      </p>

                      {/* Action Buttons */}
                      <div className="flex gap-2 flex-wrap">
                        {/* Generate Button */}
                        {!isGenerated ? (
                          <Button
                            size="sm"
                            variant="outline"
                            onClick={() => handleGenerateSingleDiagram(type)}
                            disabled={!selectedProject || isGenerating}
                            className="text-xs"
                          >
                            {isGenerating ? (
                              <>
                                <Loader2 className="h-3 w-3 mr-1 animate-spin" />
                                Generating...
                              </>
                            ) : (
                              <>
                                <ImageIcon className="h-3 w-3 mr-1" />
                                Generate
                              </>
                            )}
                          </Button>
                        ) : (
                          <>
                            {/* View Generated Image */}
                            <Button
                              size="sm"
                              variant="outline"
                              onClick={() => handleViewDiagram(type)}
                              className="text-xs"
                            >
                              <Eye className="h-3 w-3 mr-1" />
                              View
                            </Button>

                            {/* Edit Button */}
                            <Button
                              size="sm"
                              variant="outline"
                              onClick={() => handleEditDiagram(type)}
                              className="text-xs"
                            >
                              <Edit3 className="h-3 w-3 mr-1" />
                              Edit
                            </Button>

                            {/* Download Button */}
                            <Button
                              size="sm"
                              variant="outline"
                              onClick={() => handleDownloadDiagram(type)}
                              className="text-xs"
                            >
                              <Download className="h-3 w-3 mr-1" />
                              Download
                            </Button>

                            {/* Regenerate Button */}
                            <Button
                              size="sm"
                              variant="ghost"
                              onClick={() => handleGenerateSingleDiagram(type)}
                              disabled={isGenerating}
                              className="text-xs"
                            >
                              {isGenerating ? (
                                <Loader2 className="h-3 w-3 animate-spin" />
                              ) : (
                                <>↻ Regenerate</>
                              )}
                            </Button>
                          </>
                        )}
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Generate Button */}
          <Button
            onClick={handleGenerateDiagrams}
            disabled={loading || !selectedProject || selectedDiagramTypes.length === 0}
            className="w-full"
            size="lg"
          >
            {loading ? (
              <>
                <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                Generating Diagrams...
              </>
            ) : (
              <>
                <FileImage className="mr-2 h-4 w-4" />
                Generate {selectedDiagramTypes.length} Diagram
                {selectedDiagramTypes.length !== 1 ? 's' : ''}
              </>
            )}
          </Button>

          {/* Error Display */}
          {error && (
            <Alert variant="destructive">
              <XCircle className="h-4 w-4" />
              <AlertDescription>{error}</AlertDescription>
            </Alert>
          )}
        </CardContent>
      </Card>

      {/* Generation Results */}
      {generationResults && (
        <Card>
          <CardHeader>
            <CardTitle>Generation Results</CardTitle>
            <CardDescription>
              {generationResults.success_count} of {generationResults.total_count} diagrams
              generated successfully
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {Object.entries(generationResults.diagrams).map(([type, result]) => {
                const metadata = diagramMetadata[type] || {
                  name: type,
                  icon: '📄',
                };

                const isSuccess = result.status === 'success';
                const projectId = typeof selectedProject === 'object' ? selectedProject?.id : selectedProject;
                const imageUrl = isSuccess ? getDiagramImageUrl(projectId, type) : null;

                return (
                  <div
                    key={type}
                    className={`flex flex-col gap-3 p-4 rounded-lg border ${
                      isSuccess ? 'bg-green-50 border-green-200' : 'bg-red-50 border-red-200'
                    }`}
                  >
                    {/* Header */}
                    <div className="flex items-center justify-between">
                      <div className="flex items-center gap-3">
                        {isSuccess ? (
                          <CheckCircle2 className="h-5 w-5 text-green-600" />
                        ) : (
                          <XCircle className="h-5 w-5 text-red-600" />
                        )}
                        <div>
                          <div className="flex items-center gap-2">
                            <span className="text-lg">{metadata.icon}</span>
                            <span className="font-medium">{metadata.name}</span>
                          </div>
                          {isSuccess ? (
                            <p className="text-sm text-gray-600">
                              {result.size_kb} KB • {result.filename}
                            </p>
                          ) : (
                            <p className="text-sm text-red-600">{result.message}</p>
                          )}
                        </div>
                      </div>

                      {/* Action Buttons */}
                      {isSuccess && (
                        <div className="flex gap-2">
                          <Button
                            variant="outline"
                            size="sm"
                            onClick={() => handleViewDiagram(type)}
                          >
                            <Eye className="h-4 w-4 mr-1" />
                            View
                          </Button>
                          <Button
                            variant="outline"
                            size="sm"
                            onClick={() => handleEditDiagram(type)}
                          >
                            <Edit3 className="h-4 w-4 mr-1" />
                            Edit
                          </Button>
                          <Button
                            variant="outline"
                            size="sm"
                            onClick={() => handleDownloadDiagram(type)}
                          >
                            <Download className="h-4 w-4 mr-1" />
                            Download
                          </Button>
                        </div>
                      )}
                    </div>

                    {/* Image Preview */}
                    {isSuccess && imageUrl && (
                      <div className="mt-3">
                        <div className="border border-gray-300 rounded-lg overflow-hidden bg-white shadow-sm">
                          <img
                            src={imageUrl}
                            alt={`${metadata.name} diagram`}
                            className="w-full h-auto max-h-96 object-contain"
                            onError={(e) => {
                              e.target.style.display = 'none';
                              e.target.nextSibling.style.display = 'flex';
                            }}
                          />
                          <div
                            className="hidden w-full h-48 items-center justify-center bg-gray-100 text-gray-500"
                          >
                            <div className="text-center">
                              <ImageIcon className="h-12 w-12 mx-auto mb-2 opacity-50" />
                              <p>Image preview unavailable</p>
                              <Button
                                size="sm"
                                variant="link"
                                onClick={() => handleViewDiagram(type)}
                              >
                                View in new tab
                              </Button>
                            </div>
                          </div>
                        </div>
                      </div>
                    )}
                  </div>
                );
              })}
            </div>

            {/* Summary */}
            <div className="mt-4 p-4 bg-gray-50 rounded-lg">
              <div className="grid grid-cols-2 gap-4 text-sm">
                <div>
                  <span className="text-gray-600">Total Diagrams:</span>
                  <span className="ml-2 font-semibold">
                    {generationResults.total_count}
                  </span>
                </div>
                <div>
                  <span className="text-gray-600">Successful:</span>
                  <span className="ml-2 font-semibold text-green-600">
                    {generationResults.success_count}
                  </span>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  );
};

export default DiagramGeneration;
