import React, { useState, useEffect } from 'react';
import { fetchProjectByTitle, fetchAllProjects } from '../lib/projectApi';

const ProjectDataTest = () => {
  const [projects, setProjects] = useState([]);
  const [aiProject, setAiProject] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [debugInfo, setDebugInfo] = useState('');

  useEffect(() => {
    const loadData = async () => {
      try {
        setLoading(true);
        setError(null);
        setDebugInfo('Starting data fetch...');

        // Try to fetch all projects first
        console.log('Fetching all projects...');
        setDebugInfo('Fetching all projects...');
        
        const allProjects = await fetchAllProjects();
        console.log('All projects response:', allProjects);
        console.log('Type of response:', typeof allProjects);
        console.log('Is array:', Array.isArray(allProjects));
        
        if (allProjects && allProjects.length > 0) {
          console.log('First project structure:', allProjects[0]);
          console.log('First project keys:', Object.keys(allProjects[0]));
        }
        
        setDebugInfo(`Received ${allProjects?.length || 0} projects. Type: ${typeof allProjects}`);
        
        // Handle the projects array properly
        const projectsArray = Array.isArray(allProjects) ? allProjects : [];
        setProjects(projectsArray);

        // Try to fetch the specific AI project
        if (projectsArray.length > 0) {
          console.log('Searching for AI project...');
          setDebugInfo(prev => prev + '\nSearching for AI project...');
          
          const aiProject = projectsArray.find(p => 
            p.title && p.title.toLowerCase().includes('artificial')
          );
          
          if (aiProject) {
            console.log('Found AI project:', aiProject);
            setDebugInfo(prev => prev + `\nFound AI project: ${aiProject.title}`);
            setAiProject(aiProject);
          } else {
            // Try the API endpoint as fallback
            try {
              setDebugInfo(prev => prev + '\nTrying API fallback...');
              const aiProjectData = await fetchProjectByTitle('Artificial Intelligent');
              console.log('AI project from API:', aiProjectData);
              setDebugInfo(prev => prev + `\nAPI fallback successful: ${aiProjectData.title}`);
              setAiProject(aiProjectData);
            } catch (apiError) {
              console.log('API fallback failed:', apiError);
              setDebugInfo(prev => prev + `\nAPI fallback failed: ${apiError.message}`);
            }
          }
        } else {
          setDebugInfo(prev => prev + '\nNo projects found to search through');
        }

      } catch (err) {
        console.error('Error loading project data:', err);
        setError(err.message);
        setDebugInfo(prev => prev + `\nError: ${err.message}`);
      } finally {
        setLoading(false);
      }
    };

    loadData();
  }, []);

  if (loading) {
    return <div className="p-4">Loading project data...</div>;
  }

  return (
    <div className="p-6 max-w-4xl mx-auto">
      <h1 className="text-2xl font-bold mb-6">Project Data Test</h1>
      
      {/* Debug Information */}
      <div className="mb-6 p-4 bg-gray-100 rounded-lg">
        <h3 className="text-lg font-semibold mb-2">Debug Info:</h3>
        <pre className="text-sm text-gray-700 whitespace-pre-wrap">{debugInfo}</pre>
      </div>
      
      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          <strong>Error:</strong> {error}
        </div>
      )}

      <div className="space-y-6">
        <div>
          <h2 className="text-xl font-semibold mb-3">All Projects ({projects.length})</h2>
          {projects.length > 0 ? (
            <div className="grid gap-4">
              {projects.map((project, index) => (
                <div key={project._id || project.id || index} className="border rounded-lg p-4 bg-gray-50">
                  <h3 className="font-semibold">{project.title || 'No Title'}</h3>
                  <p className="text-sm text-gray-600">{project.focus_domain || project.category || 'No Category'}</p>
                  <p className="text-sm mt-2">{project.description || 'No Description'}</p>
                  {project.version && (
                    <p className="text-xs text-gray-500 mt-1">Version: {project.version}</p>
                  )}
                  {project.subcategories && project.subcategories.length > 0 && (
                    <div className="mt-2">
                      <span className="text-xs font-medium">Categories: </span>
                      <span className="text-xs text-gray-600">{project.subcategories.join(', ')}</span>
                    </div>
                  )}
                  <div className="mt-2 text-xs text-gray-500">
                    <strong>Raw keys:</strong> {Object.keys(project).join(', ')}
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500">No projects found</p>
          )}
        </div>

        <div>
          <h2 className="text-xl font-semibold mb-3">AI Project (by title)</h2>
          {aiProject ? (
            <div className="border rounded-lg p-4 bg-blue-50">
              <h3 className="font-semibold">{aiProject.title}</h3>
              <p className="text-sm text-gray-600">{aiProject.focus_domain || aiProject.category}</p>
              <p className="text-sm mt-2">{aiProject.description}</p>
              {aiProject.version && (
                <div className="mt-3">
                  <strong>Version:</strong> {aiProject.version}
                </div>
              )}
              {aiProject.subcategories && aiProject.subcategories.length > 0 && (
                <div className="mt-3">
                  <strong>Subcategories:</strong> {aiProject.subcategories.join(', ')}
                </div>
              )}
              {aiProject.projects && aiProject.projects.length > 0 && (
                <div className="mt-3">
                  <strong>Sample Projects:</strong>
                  <ul className="list-disc list-inside ml-4 mt-1">
                    {aiProject.projects.slice(0, 3).map((subProject, index) => (
                      <li key={index} className="text-sm">
                        {subProject.name} - {subProject.description}
                      </li>
                    ))}
                  </ul>
                </div>
              )}
              {aiProject.total_projects && (
                <div className="mt-3">
                  <strong>Total Projects:</strong> {aiProject.total_projects}
                </div>
              )}
            </div>
          ) : (
            <p className="text-gray-500">AI project not found</p>
          )}
        </div>
      </div>
    </div>
  );
};

export default ProjectDataTest;
