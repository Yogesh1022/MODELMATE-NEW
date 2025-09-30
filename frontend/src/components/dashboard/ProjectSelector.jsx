import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { 
  Search, 
  Filter, 
  Sparkles, 
  ArrowRight,
  Clock,
  Star,
  Users,
  Code2,
  Database,
  Globe,
  Smartphone,
  Shield,
  BarChart3,
  Blocks,
  Cpu
} from 'lucide-react';
import LoadingSpinner from '@/components/LoadingSpinner';
import { 
  fetchProjectsByCategory, 
  fetchProjectsByTitle, 
  generateProject,
  mapCategoryToBackend,
  mapCategoryToFrontend 
} from '@/lib/projectApi';

const ProjectSelector = ({ selectedCategory, onProjectSelect, onCategoryChange, aiProjectData, allProjectsData, dataLoading }) => {
  const [projects, setProjects] = useState([]);
  const [filteredProjects, setFilteredProjects] = useState([]);
  const [searchTerm, setSearchTerm] = useState('');
  const [sortBy, setSortBy] = useState('name');
  const [isLoading, setIsLoading] = useState(false);
  const [customPrompt, setCustomPrompt] = useState('');
  const [error, setError] = useState(null);

  // Category icons mapping
  const categoryIcons = {
    ai: Sparkles,
    web: Globe,
    mobile: Smartphone,
    security: Shield,
    data: BarChart3,
    blockchain: Blocks,
    iot: Cpu,
    software: Code2
  };

  // Filter projects based on category and search
  useEffect(() => {
    try {
      setIsLoading(true);
      setError(null);

      console.log('ProjectSelector: Loading projects...', {
        selectedCategory,
        allProjectsDataLength: allProjectsData?.length || 0,
        allProjectsData: allProjectsData
      });

      // Debug: Show first few items of allProjectsData to understand structure
      if (allProjectsData && allProjectsData.length > 0) {
        console.log('ProjectSelector: First 3 data items:', allProjectsData.slice(0, 3));
        console.log('ProjectSelector: Sample data structure:', {
          firstItem: allProjectsData[0],
          hasMetadata: !!allProjectsData[0]?.metadata,
          hasDomain: !!allProjectsData[0]?.domain,
          hasProjects: !!allProjectsData[0]?.projects,
          projects: allProjectsData[0]?.projects?.length || 0
        });
      }

      let projectsToDisplay = [];
      
      if (selectedCategory && allProjectsData.length > 0) {
        console.log('ProjectSelector: Filtering by category:', selectedCategory);
        
        // Only filter if we actually have a valid category selection
        if (selectedCategory !== 'all' && selectedCategory !== null) {
          console.log('ProjectSelector: Looking for category match...');
          
          // Try multiple ways to match the category
          const domainDocument = allProjectsData.find((d, index) => {
            // Check various possible domain property locations and formats
            const domain1 = d?.metadata?.domain || '';
            const domain2 = d?.domain || '';
            const domain3 = d?.category || '';
            const title = d?.title || '';
            
            // Handle both string and object selectedCategory
            const categoryId = selectedCategory?.id || selectedCategory;
            const categoryName = selectedCategory?.name || selectedCategory;
            
            console.log(`ProjectSelector: Checking item ${index}:`, {
              domain1,
              domain2, 
              domain3,
              title,
              categoryId,
              categoryName,
              fullItem: d
            });
            
            // Try matching with different formats and mappings
            const matches = [
              // Direct string matches
              domain1.toLowerCase() === categoryId?.toLowerCase(),
              domain2.toLowerCase() === categoryId?.toLowerCase(),
              domain3.toLowerCase() === categoryId?.toLowerCase(),
              title.toLowerCase() === categoryId?.toLowerCase(),
              
              // With underscores
              domain1.toLowerCase().replace(/\s/g, '_') === categoryId?.toLowerCase(),
              domain2.toLowerCase().replace(/\s/g, '_') === categoryId?.toLowerCase(),
              title.toLowerCase().replace(/\s/g, '_') === categoryId?.toLowerCase(),
              
              // Category name matches
              domain1.toLowerCase() === categoryName?.toLowerCase(),
              domain2.toLowerCase() === categoryName?.toLowerCase(),
              title.toLowerCase() === categoryName?.toLowerCase(),
              
              // Special cases for common categories
              domain1.toLowerCase().includes('artificial') && categoryId === 'ai',
              domain2.toLowerCase().includes('artificial') && categoryId === 'ai',
              title.toLowerCase().includes('artificial') && categoryId === 'ai',
              domain1.toLowerCase().includes('security') && categoryId === 'security',
              domain2.toLowerCase().includes('security') && categoryId === 'security',
              title.toLowerCase().includes('security') && categoryId === 'security',
              domain1.toLowerCase().includes('cyber') && categoryId === 'security',
              domain2.toLowerCase().includes('cyber') && categoryId === 'security',
              title.toLowerCase().includes('cyber') && categoryId === 'security',
              
              // Web development
              domain1.toLowerCase().includes('web') && categoryId === 'web',
              domain2.toLowerCase().includes('web') && categoryId === 'web',
              title.toLowerCase().includes('web') && categoryId === 'web',
              
              // Mobile
              domain1.toLowerCase().includes('mobile') && categoryId === 'mobile',
              domain2.toLowerCase().includes('mobile') && categoryId === 'mobile',
              title.toLowerCase().includes('mobile') && categoryId === 'mobile',
              domain1.toLowerCase().includes('app') && categoryId === 'mobile',
              domain2.toLowerCase().includes('app') && categoryId === 'mobile',
              title.toLowerCase().includes('app') && categoryId === 'mobile'
            ];
            
            const isMatch = matches.some(match => match);
            if (isMatch) {
              console.log(`ProjectSelector: Found match at index ${index}!`, d);
            }
            
            return isMatch;
          });
          
          console.log('ProjectSelector: Found domain document:', domainDocument);
          
          if (domainDocument?.projects) {
            projectsToDisplay = domainDocument.projects;
          } else if (domainDocument && Array.isArray(domainDocument)) {
            // If the document itself is an array of projects
            projectsToDisplay = domainDocument;
          }
        } else {
          // If category is 'all' or null, show all projects
          projectsToDisplay = allProjectsData.flatMap(d => {
            if (d?.projects && Array.isArray(d.projects)) {
              return d.projects;
            } else if (Array.isArray(d)) {
              return d;
            } else {
              return [];
            }
          });
        }
      } else if (allProjectsData.length > 0) {
        console.log('ProjectSelector: No category selected, showing all projects');
        // If no category is selected, flatten all projects into a single array
        projectsToDisplay = allProjectsData.flatMap(d => {
          if (d?.projects && Array.isArray(d.projects)) {
            return d.projects;
          } else if (Array.isArray(d)) {
            return d;
          } else {
            return [];
          }
        });
      }
      
      console.log('ProjectSelector: Projects to display:', projectsToDisplay?.length || 0);
      
      // Limit the number of projects to prevent performance issues
      const limitedProjects = projectsToDisplay.slice(0, 50); // Show max 50 projects
      console.log('ProjectSelector: Limited projects:', limitedProjects.length);
      
      setProjects(limitedProjects);
      setFilteredProjects(limitedProjects);

    } catch (err) {
      console.error('ProjectSelector: Error loading projects:', err);
      setError('Failed to load projects');
      setProjects([]);
      setFilteredProjects([]);
    } finally {
      setIsLoading(false);
    }
  }, [selectedCategory, allProjectsData]);  // Enhanced search with API support for title-based filtering
  useEffect(() => {
    const searchProjects = async () => {
      if (searchTerm.trim().length > 2) {
        setIsLoading(true);
        try {
          // Search projects by title using API
          const backendCategory = selectedCategory ? mapCategoryToBackend(selectedCategory.id) : null;
          const searchResults = await fetchProjectsByTitle(searchTerm, backendCategory, {
            limit: 50,
            skip: 0
          });
          
          // Transform search results
          const transformedResults = searchResults.map(project => ({
            id: project.id,
            name: project.name,
            description: project.description,
            idea: project.idea,
            tags: project.tags || [],
            difficulty: project.difficulty || 'Intermediate',
            estimatedTime: project.estimated_duration || '2-4 weeks',
            popularity: 4.0 + Math.random() * 1,
            category: mapCategoryToFrontend(project.category),
            sdlc: project.sdlc,
            diagrams: project.diagrams,
            createdBy: project.created_by,
            isGenerated: project.is_generated,
            createdAt: project.created_at,
            updatedAt: project.updated_at
          }));
          
          setFilteredProjects(transformedResults);
        } catch (error) {
          console.error('Search error:', error);
          // Fallback to local filtering
          const filtered = projects.filter(project =>
            (project?.name || '').toLowerCase().includes(searchTerm.toLowerCase()) ||
            (project?.description || '').toLowerCase().includes(searchTerm.toLowerCase()) ||
            (project?.tags || []).some(tag => (tag || '').toLowerCase().includes(searchTerm.toLowerCase()))
          );
          setFilteredProjects(filtered);
        } finally {
          setIsLoading(false);
        }
      } else {
        // Local filtering for short terms or empty search
        const filtered = projects.filter(project =>
          (project?.title || project?.name || '').toLowerCase().includes(searchTerm.toLowerCase()) ||
          (project?.description || '').toLowerCase().includes(searchTerm.toLowerCase()) ||
          (project?.tags || []).some(tag => (tag || '').toLowerCase().includes(searchTerm.toLowerCase()))
        );
        setFilteredProjects(filtered);
      }
    };

    // Debounce search
    const timeoutId = setTimeout(searchProjects, 300);
    return () => clearTimeout(timeoutId);
  }, [searchTerm, projects, selectedCategory]);

  // Sort projects
  useEffect(() => {
    const sorted = [...filteredProjects].sort((a, b) => {
      switch (sortBy) {
        case 'name':
          return (a?.name || '').localeCompare(b?.name || '');
        case 'popularity':
          return (b?.popularity || 0) - (a?.popularity || 0);
        case 'difficulty':
          const difficultyOrder = { 'Beginner': 1, 'Intermediate': 2, 'Advanced': 3, 'Expert': 4 };
          return difficultyOrder[a?.difficulty || 'Intermediate'] - difficultyOrder[b?.difficulty || 'Intermediate'];
        default:
          return 0;
      }
    });

    setFilteredProjects(sorted);
  }, [sortBy]);

  // Handle custom prompt submission using AI generation API
  const handleCustomPrompt = async () => {
    if (!customPrompt.trim()) return;

    setIsLoading(true);
    setError(null);
    
    try {
      // Determine category for generation
      const categoryId = selectedCategory?.id || 'artificial_intelligence';
      const categoryName = selectedCategory?.name || 'Artificial Intelligence';
      
      // Call the new API endpoint to generate project
      const token = localStorage.getItem('auth_token');
      const response = await fetch('http://localhost:8000/api/projects/generate', {
        method: 'POST',
        credentials: 'include',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json',
          'Origin': 'http://localhost:5173',
          ...(token && { 'Authorization': `Bearer ${token}` })
        },
        body: JSON.stringify({
          prompt: customPrompt,
          category: categoryName  // Use the category name instead of ID
        })
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || 'Failed to generate project');
      }

      const data = await response.json();
      console.log('ProjectSelector: AI generation response:', data);
      
      // Handle the new API response format
      const projectData = data.project || data;
      const projectId = data.project_id || projectData.id || `generated_${Date.now()}`;
      
      const generatedProject = {
        id: projectId,
        name: projectData.name || `Generated ${categoryName} Project`,
        description: projectData.description || 'AI generated project description',
        idea: projectData.idea || customPrompt,
        tags: projectData.tags || ['AI Generated', categoryName],
        difficulty: projectData.difficulty || 'Intermediate',
        estimatedTime: projectData.estimated_duration || '2-4 weeks',
        popularity: projectData.popularity || 4.0,
        category: categoryId,
        categoryName: categoryName,
        sdlc: projectData.sdlc || {},
        diagrams: projectData.diagrams || {},
        isGenerated: true,
        generatedAt: projectData.created_at || new Date().toISOString(),
        sourcePrompt: customPrompt,
        domainId: data.domain_id // Store domain ID for reference
      };
      
      console.log('ProjectSelector: Generated project object:', generatedProject);
      
      // Add the generated project to the current projects list
      const updatedProject = {
        ...generatedProject,
        key: `generated_${Date.now()}`, // Ensure unique key
        domain: categoryName || 'AI/ML', // Ensure domain is set
      };
      
      // Add to projects list and select it
      setProjects(prevProjects => [...prevProjects, updatedProject]);
      setFilteredProjects(prevFiltered => [...prevFiltered, updatedProject]);
      onProjectSelect(updatedProject);
      setCustomPrompt(''); // Clear the prompt
      
      // Show success message
      console.log(`ProjectSelector: Successfully generated and stored project in ${categoryName} domain`);
      
      // Optionally trigger a refresh of all projects data to show the new project in the database
      if (typeof window !== 'undefined') {
        // Emit a custom event to trigger data refresh in parent component
        window.dispatchEvent(new CustomEvent('projectGenerated', { 
          detail: { 
            project: updatedProject, 
            category: categoryName,
            domainId: data.domain_id
          } 
        }));
      }
      
      
    } catch (error) {
      console.error('Error generating project:', error);
      setError(
        error.response?.data?.detail || 
        error.message || 
        'Failed to generate project. Please try again.'
      );
    } finally {
      setIsLoading(false);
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

  if (isLoading) {
    return <LoadingSpinner message="Loading projects..." />;
  }

  return (
    <div className="space-y-6">
      {/* Custom Prompt Section */}
      <Card className="bg-gradient-to-r from-purple-50 to-pink-50 dark:from-purple-900/20 dark:to-pink-900/20 border-purple-200 dark:border-purple-800">
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <Sparkles className="h-5 w-5 text-purple-600" />
            <span>AI Project Generator</span>
          </CardTitle>
          <CardDescription>
            Describe your project idea and let our AI assistant generate a custom project plan for you.
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="flex space-x-2">
            <Input
              placeholder="E.g., 'A mobile app for tracking daily habits with gamification'"
              value={customPrompt}
              onChange={(e) => setCustomPrompt(e.target.value)}
              className="flex-1"
            />
            <Button onClick={handleCustomPrompt} disabled={!customPrompt.trim()}>
              <Sparkles className="h-4 w-4 mr-2" />
              Generate
            </Button>
          </div>
        </CardContent>
      </Card>

      {/* Error Display */}
      {error && (
        <Card className="border-red-200 dark:border-red-800 bg-red-50 dark:bg-red-900/20">
          <CardContent className="pt-6">
            <div className="flex items-center space-x-2 text-red-600 dark:text-red-400">
              <Shield className="h-4 w-4" />
              <span className="text-sm font-medium">Error: {error}</span>
            </div>
          </CardContent>
        </Card>
      )}

      {/* Search and Filter Section */}
      <div className="flex flex-col sm:flex-row gap-4">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-muted-foreground" />
          <Input
            placeholder="Search projects..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="pl-10"
          />
        </div>
        <Select value={sortBy} onValueChange={setSortBy}>
          <SelectTrigger className="w-full sm:w-48">
            <Filter className="h-4 w-4 mr-2" />
            <SelectValue placeholder="Sort by" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="name">Name</SelectItem>
            <SelectItem value="popularity">Popularity</SelectItem>
            <SelectItem value="difficulty">Difficulty</SelectItem>
          </SelectContent>
        </Select>
      </div>

      {/* Category Header */}
      {selectedCategory && (
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-3">
            {React.createElement(categoryIcons[selectedCategory.id] || Code2, {
              className: "h-6 w-6 text-primary"
            })}
            <div>
              <h2 className="text-xl font-semibold">{selectedCategory.name}</h2>
              <p className="text-sm text-muted-foreground">{selectedCategory.description}</p>
            </div>
          </div>
          <Button variant="outline" onClick={() => onCategoryChange(null)}>
            View All Categories
          </Button>
        </div>
      )}

      {/* Projects Grid */}
      <AnimatePresence>
        {filteredProjects.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {filteredProjects.map((project, index) => (
              <motion.div
                key={project.id}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -20 }}
                transition={{ duration: 0.3, delay: index * 0.1 }}
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
              >
                <Card 
                  className="h-full cursor-pointer hover:shadow-lg transition-all duration-200 border-2 hover:border-primary/50"
                  onClick={() => onProjectSelect(project)}
                >
                  <CardHeader className="pb-3">
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <CardTitle className="text-lg mb-2 line-clamp-1">
                          {project?.name || 'Untitled Project'}
                        </CardTitle>
                        <CardDescription className="line-clamp-2 mb-3">
                          {project?.description || 'No description available'}
                        </CardDescription>
                      </div>
                      <div className="flex items-center space-x-1 text-yellow-500">
                        <Star className="h-4 w-4 fill-current" />
                        <span className="text-sm font-medium">{project?.popularity || 4.0}</span>
                      </div>
                    </div>
                  </CardHeader>
                  
                  <CardContent className="pt-0">
                    <div className="space-y-3">
                      {/* Tags */}
                      <div className="flex flex-wrap gap-1">
                        {(project.tags || []).slice(0, 3).map((tag) => (
                          <Badge key={tag} variant="secondary" className="text-xs">
                            {tag}
                          </Badge>
                        ))}
                        {(project.tags || []).length > 3 && (
                          <Badge variant="outline" className="text-xs">
                            +{(project.tags || []).length - 3}
                          </Badge>
                        )}
                      </div>
                      
                      {/* Project Info */}
                      <div className="flex items-center justify-between text-sm">
                        <div className="flex items-center space-x-2">
                          <Clock className="h-4 w-4 text-muted-foreground" />
                          <span className="text-muted-foreground">{project?.estimatedTime || '2-4 weeks'}</span>
                        </div>
                        <Badge className={getDifficultyColor(project?.difficulty || 'Intermediate')}>
                          {project?.difficulty || 'Intermediate'}
                        </Badge>
                      </div>
                      
                      {/* Action Button */}
                      <Button className="w-full mt-3" size="sm">
                        View Details
                        <ArrowRight className="h-4 w-4 ml-2" />
                      </Button>
                    </div>
                  </CardContent>
                </Card>
              </motion.div>
            ))}
          </div>
        ) : (
          <Card className="text-center py-12">
            <CardContent>
              <div className="text-muted-foreground">
                <Search className="h-12 w-12 mx-auto mb-4 opacity-50" />
                <h3 className="text-lg font-semibold mb-2">No projects found</h3>
                <p>Try adjusting your search terms or select a different category.</p>
              </div>
            </CardContent>
          </Card>
        )}
      </AnimatePresence>
    </div>
  );
};

export default ProjectSelector;

