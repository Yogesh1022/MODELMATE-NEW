// API endpoints for project management
const API_URL = 'http://localhost:8000';

export const fetchProjectCategories = async () => {
  try {
    const response = await fetch(`${API_URL}/api/projects/categories`, {
      method: 'GET',
      headers: getAuthHeaders(),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to fetch project categories');
    }

    const data = await response.json();
    return data.categories || [];
  } catch (error) {
    console.error('Error fetching project categories:', error);
    throw error;
  }
};

// Helper function to get auth headers
const getAuthHeaders = () => {
  const token = localStorage.getItem('auth_token');
  return {
    'Content-Type': 'application/json',
    ...(token && { 'Authorization': `Bearer ${token}` }),
  };
};

// Fetch all projects
export const fetchAllProjects = async () => {
  try {
    // Try the raw endpoint first for debugging
    const response = await fetch(`${API_URL}/api/projects/raw`, {
      method: 'GET',
      headers: getAuthHeaders(),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to fetch projects');
    }

    const data = await response.json();
    console.log('Raw projects data:', data);
    
    // Return the projects array from the raw response
    return data.projects || [];
  } catch (error) {
    console.error('Error fetching all projects:', error);
    
    // Fallback to regular endpoint
    try {
      const fallbackResponse = await fetch(`${API_URL}/api/projects/`, {
        method: 'GET',
        headers: getAuthHeaders(),
      });

      if (!fallbackResponse.ok) {
        throw new Error('Fallback request also failed');
      }

      return await fallbackResponse.json();
    } catch (fallbackError) {
      console.error('Fallback also failed:', fallbackError);
      throw error; // Throw original error
    }
  }
};

// Fetch project by title
export const fetchProjectByTitle = async (title) => {
  try {
    // Use the raw endpoint to get all projects first
    const response = await fetch(`${API_URL}/api/projects/raw`, {
      method: 'GET',
      headers: getAuthHeaders(),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to fetch projects');
    }

    const data = await response.json();
    console.log('Raw API response:', data);

    // Ensure data.projects exists and is an array
    if (!data || !Array.isArray(data.projects)) {
      console.error('Invalid API response format:', data);
      throw new Error('Invalid API response format');
    }
    
    // Search for the project with matching title
    console.log('Available project titles:', data.projects.map(p => p.title).filter(Boolean));
    
    const project = data.projects.find(p => 
      p && p.title && 
      p.title.toLowerCase().trim() === title.toLowerCase().trim()
    );
    
    if (project) {
      console.log('Found project by title:', project);
      return project;
    } else {
      throw new Error(`Project with title '${title}' not found`);
    }
    
  } catch (error) {
    console.error('Error fetching project by title:', error);
    throw error;
  }
};

// Fetch projects by category
export const fetchProjectsByCategory = async (category) => {
  try {
    const response = await fetch(`${API_URL}/api/projects/category/${encodeURIComponent(category)}`, {
      method: 'GET',
      headers: getAuthHeaders(),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to fetch projects by category');
    }

    return await response.json();
  } catch (error) {
    console.error('Error fetching projects by category:', error);
    throw error;
  }
};

// Search projects
export const searchProjects = async (query, category = null) => {
  try {
    const response = await fetch(`${API_URL}/api/projects/search`, {
      method: 'POST',
      headers: getAuthHeaders(),
      body: JSON.stringify({
        query,
        category
      }),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to search projects');
    }

    return await response.json();
  } catch (error) {
    console.error('Error searching projects:', error);
    throw error;
  }
};

// Legacy function names for compatibility
export const fetchProjectsByTitle = fetchProjectByTitle;
export const generateProject = async (query, category) => {
  // For now, just search existing projects
  return searchProjects(query, category);
};

// Category mapping functions
export const mapCategoryToBackend = (frontendCategory) => {
  const mapping = {
    'ai': 'Artificial Intelligence',
    'web': 'Web Development',
    'mobile': 'Mobile Development',
    'security': 'Cybersecurity',
    'data': 'Data Science',
    'blockchain': 'Blockchain',
    'iot': 'IoT',
    'gaming': 'Game Development'
  };
  return mapping[frontendCategory] || frontendCategory;
};

export const mapCategoryToFrontend = (backendCategory) => {
  const mapping = {
    'Artificial Intelligence': 'ai',
    'Web Development': 'web',
    'Mobile Development': 'mobile',
    'Cybersecurity': 'security',
    'Data Science': 'data',
    'Blockchain': 'blockchain',
    'IoT': 'iot',
    'Game Development': 'gaming'
  };
  return mapping[backendCategory] || backendCategory.toLowerCase();
};
