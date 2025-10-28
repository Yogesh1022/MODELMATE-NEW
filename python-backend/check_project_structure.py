"""
Check MongoDB project structure to understand the ID field issue
"""
from config.database import get_db
import json

db = get_db()

# Get first project
project = db.projects.find_one()

if project:
    print("=" * 60)
    print("FIRST MONGODB PROJECT STRUCTURE:")
    print("=" * 60)
    
    # Convert ObjectId to string for JSON serialization
    project_dict = {
        k: str(v) if k == '_id' else v 
        for k, v in project.items()
    }
    
    print(json.dumps(project_dict, indent=2, default=str))
    
    print("\n" + "=" * 60)
    print("KEY FIELDS:")
    print("=" * 60)
    print(f"_id: {project.get('_id')}")
    print(f"id field exists: {'id' in project}")
    if 'id' in project:
        print(f"id value: {project.get('id')}")
    print(f"name: {project.get('name')}")
    print(f"category: {project.get('category')}")
    
    print("\n" + "=" * 60)
    print("ALL FIELD NAMES:")
    print("=" * 60)
    print(list(project.keys()))
else:
    print("No projects found in database!")
