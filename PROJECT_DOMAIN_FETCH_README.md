# Project Domain-wise Fetching Functionality

This document explains the implementation of the domain-wise project fetching functionality that retrieves project data from the database backend using title fields when users click project categories from the dashboard.

## Overview

The system now supports fetching projects from the database based on domain categories with enhanced title-based filtering capabilities. When users click on project categories in the dashboard, the system:

1. Maps frontend category IDs to backend category names
2. Fetches projects from the database using specialized API endpoints
3. Filters projects based on the title field (stored as `name` in the database)
4. Supports real-time search within titles and across all project metadata

## Key Components

### 1. Frontend API Service (`/src/lib/projectApi.js`)

**Main Functions:**

- `fetchProjectsByCategory(category, options)` - Fetches projects by domain/category
- `fetchProjectsByTitle(titleQuery, category, options)` - Searches projects by title
- `mapCategoryToBackend(frontendCategory)` - Maps UI categories to backend categories
- `mapCategoryToFrontend(backendCategory)` - Maps backend categories to UI categories

**Usage Example:**
```javascript
// Fetch AI projects with title filtering
const projects = await fetchProjectsByCategory('AI', {
  titleFilter: 'chatbot',
  limit: 20,
  skip: 0
});

// Search projects by title across categories
const searchResults = await fetchProjectsByTitle('machine learning', 'AI', {
  limit: 50
});
```

### 2. Backend API Endpoints (`/api/project.py`)

**New Endpoints:**

- `GET /api/projects/by-domain/{category}` - Get projects by domain with optional title filtering
- `GET /api/projects/search-by-title` - Search projects by title with optional category filter

**Query Parameters:**
- `title_filter` - Filter projects by title (case-insensitive)
- `category` - Filter by specific domain/category
- `skip` - Pagination offset
- `limit` - Number of results to return

### 3. Database Model Methods (`/models/projects.py`)

**New Methods:**

- `search_by_title(title_query, category, skip, limit)` - Search projects by title using regex
- `find_projects_by_domain(category, title_filter, skip, limit)` - Find projects by domain with title filtering

## Category Mapping

The system maps between frontend display categories and backend database categories:

| Frontend ID | Backend Category | Description |
|-------------|------------------|-------------|
| `ai` | `AI` | Artificial Intelligence projects |
| `web` | `Web` | Web Development projects |
| `mobile` | `App` | Mobile App Development |
| `security` | `Cyber` | Cybersecurity projects |
| `data` | `Data Science` | Data Science projects |
| `blockchain` | `Blockchain` | Blockchain projects |
| `iot` | `IoT` | Internet of Things |
| `software` | `Software Engineering` | Software Engineering |

## Project Data Structure

Projects are stored with the following key fields used for title-based filtering:

```javascript
{
  id: string,           // Unique identifier
  name: string,         // Project title (main field for title searches)
  description: string,  // Project description
  idea: string,         // Project idea/concept
  category: string,     // Domain category
  tags: array,          // Project tags
  difficulty: string,   // Difficulty level
  estimated_duration: string, // Time estimate
  sdlc: object,         // SDLC phases
  diagrams: object,     // Diagram data
  created_by: string,   // Creator
  is_generated: boolean, // AI generated flag
  created_at: datetime, // Creation timestamp
  updated_at: datetime  // Last update timestamp
}
```

## User Interaction Flow

1. **Category Selection**: User clicks on a project category card in the dashboard
2. **API Call**: Frontend calls `fetchProjectsByCategory()` with the selected category
3. **Database Query**: Backend queries the database filtering by category
4. **Data Transformation**: Results are transformed to frontend format
5. **Display**: Projects are displayed in the ProjectSelector component

## Search Functionality

### Real-time Search
- Debounced search (300ms delay) to avoid excessive API calls
- Searches in project titles when query length > 2 characters
- Falls back to local filtering for shorter queries

### Title-based Filtering
- Case-insensitive regex search in project names
- Supports partial matches
- Can be combined with category filtering

## Error Handling

The system includes comprehensive error handling:
- API connection errors
- Invalid category validation
- Search timeout handling
- Fallback to local filtering when API fails
- User-friendly error messages

## Performance Considerations

- **Pagination**: All queries support skip/limit parameters
- **Debouncing**: Search requests are debounced to reduce server load
- **Caching**: Frontend caches results for better performance
- **Lazy Loading**: Projects are loaded on-demand when categories are selected

## Example Usage in Dashboard

```jsx
// Dashboard component selecting a category
const handleCategorySelect = (category) => {
  setSelectedCategory(category);
  // ProjectSelector will automatically fetch projects for this category
};

// ProjectSelector will call:
// fetchProjectsByCategory(mapCategoryToBackend(category.id))
```

## API Response Format

```json
{
  "projects": [
    {
      "id": "507f1f77bcf86cd799439011",
      "name": "AI Chatbot Assistant",
      "description": "Intelligent conversational AI system...",
      "category": "AI",
      "tags": ["NLP", "Machine Learning"],
      "difficulty": "Advanced",
      "estimated_duration": "8-12 weeks",
      "is_generated": true,
      "created_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

## Testing

To test the functionality:

1. Start the backend server
2. Ensure MongoDB connection is active
3. Click on different category cards in the dashboard
4. Use the search box to filter by title
5. Verify API calls in browser dev tools
6. Check database queries are properly filtered

This implementation provides a robust, scalable solution for domain-wise project fetching with enhanced title-based search capabilities.
