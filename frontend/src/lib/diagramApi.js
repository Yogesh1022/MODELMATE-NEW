/**
 * Diagram API Functions
 * Handles all diagram-related API calls to backend
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

/**
 * Get available diagram types
 */
export const getAvailableDiagramTypes = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/api/diagrams/available_types`);
    if (!response.ok) throw new Error('Failed to fetch diagram types');
    return await response.json();
  } catch (error) {
    console.error('Error fetching diagram types:', error);
    throw error;
  }
};

/**
 * List all projects from the IoT dataset
 */
export const listDatasetProjects = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/api/diagrams/dataset/projects`);
    if (!response.ok) throw new Error('Failed to fetch dataset projects');
    return await response.json();
  } catch (error) {
    console.error('Error fetching dataset projects:', error);
    throw error;
  }
};

/**
 * List all projects from MongoDB database
 * @param {string} category - Optional category filter
 * @param {number} skip - Number of projects to skip
 * @param {number} limit - Number of projects to return
 */
export const listDatabaseProjects = async (category = null, skip = 0, limit = 50) => {
  try {
    const params = new URLSearchParams({ skip, limit });
    if (category) params.append('category', category);
    
    const response = await fetch(
      `${API_BASE_URL}/api/diagrams/database/projects?${params}`
    );
    if (!response.ok) throw new Error('Failed to fetch database projects');
    return await response.json();
  } catch (error) {
    console.error('Error fetching database projects:', error);
    throw error;
  }
};

/**
 * Get all available project categories
 */
export const listProjectCategories = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/api/diagrams/database/categories`);
    if (!response.ok) throw new Error('Failed to fetch categories');
    return await response.json();
  } catch (error) {
    console.error('Error fetching categories:', error);
    throw error;
  }
};

/**
 * Generate comprehensive diagrams for a project
 * @param {string} projectId - Project ID
 * @param {string[]} diagramTypes - Array of diagram types to generate
 * @param {boolean} useDataset - Whether to use dataset or database
 */
export const generateComprehensiveDiagrams = async (
  projectId,
  diagramTypes,
  useDataset = true
) => {
  try {
    const response = await fetch(
      `${API_BASE_URL}/api/diagrams/generate_comprehensive`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          project_id: projectId,
          diagram_types: diagramTypes,
          use_dataset: useDataset,
        }),
      }
    );

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Failed to generate diagrams');
    }

    return await response.json();
  } catch (error) {
    console.error('Error generating comprehensive diagrams:', error);
    throw error;
  }
};

/**
 * Generate a single diagram for a project
 * @param {string} projectId - Project ID
 * @param {string} diagramType - Type of diagram to generate
 * @param {boolean} useDataset - Whether to use dataset or database
 */
export const generateSingleDiagram = async (
  projectId,
  diagramType,
  useDataset = true
) => {
  try {
    const response = await fetch(
      `${API_BASE_URL}/api/diagrams/generate_single`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          project_id: projectId,
          diagram_type: diagramType,
          use_dataset: useDataset,
        }),
      }
    );

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Failed to generate diagram');
    }

    return await response.json();
  } catch (error) {
    console.error('Error generating single diagram:', error);
    throw error;
  }
};

/**
 * Get diagram image URL
 * @param {string} projectId - Project ID
 * @param {string} diagramType - Type of diagram
 * @returns {string} URL to diagram image
 */
export const getDiagramImageUrl = (projectId, diagramType) => {
  return `${API_BASE_URL}/api/diagrams/${projectId}/${diagramType}/image`;
};

/**
 * Get all diagrams for a project (legacy API)
 * @param {string} projectId - Project ID
 */
export const getProjectDiagrams = async (projectId) => {
  try {
    const response = await fetch(`${API_BASE_URL}/api/diagrams/${projectId}`);
    if (!response.ok) throw new Error('Failed to fetch project diagrams');
    return await response.json();
  } catch (error) {
    console.error('Error fetching project diagrams:', error);
    throw error;
  }
};

/**
 * Generate diagram using Ollama (legacy API)
 * @param {Object} diagramData - Diagram request data
 */
export const generateDiagram = async (diagramData) => {
  try {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_BASE_URL}/api/diagrams/generate`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        ...(token && { Authorization: `Bearer ${token}` }),
      },
      body: JSON.stringify(diagramData),
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Failed to generate diagram');
    }

    return await response.json();
  } catch (error) {
    console.error('Error generating diagram:', error);
    throw error;
  }
};

/**
 * Check if diagram image exists
 * @param {string} projectId - Project ID
 * @param {string} diagramType - Type of diagram
 * @returns {Promise<boolean>} Whether the diagram exists
 */
export const checkDiagramExists = async (projectId, diagramType) => {
  try {
    const response = await fetch(
      getDiagramImageUrl(projectId, diagramType),
      { method: 'HEAD' }
    );
    return response.ok;
  } catch (error) {
    return false;
  }
};

/**
 * Download diagram image
 * @param {string} projectId - Project ID
 * @param {string} diagramType - Type of diagram
 * @param {string} filename - Optional filename
 */
export const downloadDiagram = async (projectId, diagramType, filename) => {
  try {
    const url = getDiagramImageUrl(projectId, diagramType);
    const response = await fetch(url);
    
    if (!response.ok) throw new Error('Diagram not found');
    
    const blob = await response.blob();
    const downloadUrl = window.URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = downloadUrl;
    link.download = filename || `${projectId}_${diagramType}_diagram.png`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    window.URL.revokeObjectURL(downloadUrl);
  } catch (error) {
    console.error('Error downloading diagram:', error);
    throw error;
  }
};

export default {
  getAvailableDiagramTypes,
  listDatasetProjects,
  listDatabaseProjects,
  listProjectCategories,
  generateComprehensiveDiagrams,
  generateSingleDiagram,
  getDiagramImageUrl,
  getProjectDiagrams,
  generateDiagram,
  checkDiagramExists,
  downloadDiagram,
};
