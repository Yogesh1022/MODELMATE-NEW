#!/usr/bin/env python3

import sys
import os
from datetime import datetime

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import MongoDB client directly
import pymongo

def direct_seed():
    """Directly seed database using MongoDB client"""
    try:
        # Connect to MongoDB
        client = pymongo.MongoClient('mongodb://localhost:27017/')
        db = client.sdlc_dashboard
        collection = db.projects
        
        print("Connected to MongoDB directly")
        
        # Clear existing data
        collection.delete_many({})
        print("Cleared existing projects")
        
        # Create sample projects
        projects = [
            {
                "title": "Artificial Intelligent",
                "description": "Comprehensive AI development project with machine learning capabilities",
                "version": "1.0.0",
                "focus_domain": "Artificial Intelligence",
                "subcategories": ["Machine Learning", "Deep Learning"],
                "ai_subcategories": {
                    "machine_learning": {
                        "supervised_learning": ["Classification", "Regression"],
                        "unsupervised_learning": ["Clustering"]
                    }
                },
                "projects": [
                    {
                        "id": "ai_001",
                        "name": "Smart Recommendation Engine",
                        "category": "Machine Learning",
                        "description": "AI-powered recommendation system using collaborative filtering",
                        "difficulty": "Intermediate",
                        "technologies": ["Python", "TensorFlow", "Pandas"]
                    },
                    {
                        "id": "ai_002",
                        "name": "Computer Vision Object Detection",
                        "category": "Computer Vision", 
                        "description": "Real-time object detection using YOLO",
                        "difficulty": "Advanced",
                        "technologies": ["Python", "OpenCV", "PyTorch"]
                    }
                ],
                "generated_at": datetime.utcnow().isoformat(),
                "total_projects": 2,
                "ai_specialization": {
                    "primary_focus": "Machine Learning",
                    "secondary_focus": "Computer Vision"
                },
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "title": "Web Development Portfolio",
                "description": "Full-stack web development projects with modern frameworks",
                "version": "1.0.0", 
                "focus_domain": "Web Development",
                "subcategories": ["Frontend", "Backend", "Full-Stack"],
                "ai_subcategories": {},
                "projects": [
                    {
                        "id": "web_001",
                        "name": "E-commerce Platform",
                        "category": "Full-Stack",
                        "description": "Complete e-commerce solution with React and Node.js",
                        "difficulty": "Advanced",
                        "technologies": ["React", "Node.js", "MongoDB"]
                    }
                ],
                "generated_at": datetime.utcnow().isoformat(),
                "total_projects": 1,
                "ai_specialization": {},
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            }
        ]
        
        # Insert projects
        result = collection.insert_many(projects)
        print(f"Inserted {len(result.inserted_ids)} projects")
        
        # Verify insertion
        count = collection.count_documents({})
        print(f"Total projects in database: {count}")
        
        # List projects
        print("Projects in database:")
        for project in collection.find():
            print(f"- {project['title']} ({project['focus_domain']})")
            
        print("✅ Database seeding completed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    direct_seed()
