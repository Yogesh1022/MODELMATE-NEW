#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.database import get_db
from datetime import datetime

def simple_seed():
    """Simple database seeding"""
    try:
        db = get_db()
        print("Database connected")
        
        # Clear existing data
        db.projects.delete_many({})
        print("Cleared existing projects")
        
        # Insert simple test project
        simple_project = {
            "title": "Artificial Intelligent",
            "description": "AI project for testing database integration",
            "version": "1.0.0",
            "focus_domain": "Artificial Intelligence",
            "subcategories": ["Machine Learning"],
            "ai_subcategories": {},
            "projects": [],
            "generated_at": datetime.utcnow().isoformat(),
            "total_projects": 1,
            "ai_specialization": {},
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        
        result = db.projects.insert_one(simple_project)
        print(f"Inserted project with ID: {result.inserted_id}")
        
        # Verify insertion
        count = db.projects.count_documents({})
        print(f"Total projects now: {count}")
        
        # List projects
        for proj in db.projects.find():
            print(f"Found: {proj['title']}")
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    simple_seed()
