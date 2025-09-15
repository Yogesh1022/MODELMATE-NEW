#!/usr/bin/env python3
"""
Script to seed the database with the Artificial Intelligence dataset
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.projects import Project
from config.database import init_db
import json

def seed_ai_dataset():
    """Seed the database with AI dataset"""
    
    # Initialize database
    init_db("mongodb://localhost:27017/sdlc_dashboard")
    
    # Sample AI dataset based on your provided structure
    ai_dataset = {
        "title": "Artificial Intelligent",
        "description": "Detailed artificial intelligence project dataset with enhanced PlantUML diagrams and comprehensive project structures for academic and professional development.",
        "version": "3.0.0",
        "generated_at": "2025-09-08T20:01:11.567532",
        "total_projects": 50,
        "focus_domain": "Artificial Intelligence",
        "subcategories": [
            "Machine Learning",
            "Deep Learning", 
            "Natural Language Processing",
            "Computer Vision",
            "Robotics",
            "Expert Systems",
            "Neural Networks",
            "Recommendation Systems"
        ],
        "ai_subcategories": {
            "machine_learning": {
                "supervised_learning": ["Classification", "Regression"],
                "unsupervised_learning": ["Clustering", "Dimensionality Reduction"],
                "reinforcement_learning": ["Q-Learning", "Policy Gradient"]
            },
            "deep_learning": {
                "architectures": ["CNN", "RNN", "LSTM", "GRU", "Transformer"],
                "applications": ["Image Recognition", "NLP", "Speech Recognition"]
            },
            "nlp": {
                "tasks": ["Sentiment Analysis", "Machine Translation", "Text Summarization"],
                "models": ["BERT", "GPT", "T5"]
            }
        },
        "projects": [
            {
                "id": "ai_001",
                "name": "Smart Recommendation Engine",
                "category": "Machine Learning",
                "description": "AI-powered recommendation system using collaborative filtering",
                "difficulty": "Intermediate",
                "duration": "4-6 weeks",
                "technologies": ["Python", "TensorFlow", "Pandas", "Scikit-learn"],
                "features": ["User profiling", "Content-based filtering", "Hybrid recommendations"]
            },
            {
                "id": "ai_002", 
                "name": "Computer Vision Object Detection",
                "category": "Computer Vision",
                "description": "Real-time object detection system using YOLO algorithm",
                "difficulty": "Advanced",
                "duration": "6-8 weeks",
                "technologies": ["Python", "OpenCV", "PyTorch", "YOLO"],
                "features": ["Real-time detection", "Multiple object classes", "Bounding box visualization"]
            },
            {
                "id": "ai_003",
                "name": "Natural Language Chatbot",
                "category": "Natural Language Processing", 
                "description": "Intelligent chatbot using transformer models",
                "difficulty": "Intermediate",
                "duration": "5-7 weeks",
                "technologies": ["Python", "Transformers", "Hugging Face", "Flask"],
                "features": ["Context awareness", "Multi-turn conversation", "Intent recognition"]
            },
            {
                "id": "ai_004",
                "name": "Sentiment Analysis Tool",
                "category": "Natural Language Processing",
                "description": "Social media sentiment analysis using deep learning",
                "difficulty": "Beginner",
                "duration": "3-4 weeks", 
                "technologies": ["Python", "NLTK", "TextBlob", "Twitter API"],
                "features": ["Real-time analysis", "Emotion detection", "Trend visualization"]
            },
            {
                "id": "ai_005",
                "name": "Autonomous Robot Navigation",
                "category": "Robotics",
                "description": "AI-driven robot navigation with obstacle avoidance",
                "difficulty": "Advanced",
                "duration": "8-10 weeks",
                "technologies": ["ROS", "Python", "OpenCV", "LiDAR"],
                "features": ["Path planning", "SLAM", "Obstacle avoidance"]
            }
        ],
        "ai_specialization": {
            "trending_areas": [
                "Generative AI",
                "Large Language Models", 
                "Computer Vision",
                "Reinforcement Learning"
            ],
            "industry_applications": [
                "Healthcare AI",
                "Financial AI",
                "Autonomous Vehicles",
                "Smart Manufacturing"
            ]
        }
    }
    
    # Create and save the project
    project = Project(
        title=ai_dataset["title"],
        description=ai_dataset["description"], 
        version=ai_dataset["version"],
        focus_domain=ai_dataset["focus_domain"],
        subcategories=ai_dataset["subcategories"],
        ai_subcategories=ai_dataset["ai_subcategories"],
        projects=ai_dataset["projects"],
        generated_at=ai_dataset["generated_at"],
        total_projects=ai_dataset["total_projects"],
        ai_specialization=ai_dataset["ai_specialization"]
    )
    
    if project.save():
        print("✅ AI dataset seeded successfully!")
        print(f"   Title: {project.title}")
        print(f"   Total Projects: {project.total_projects}")
        print(f"   Focus Domain: {project.focus_domain}")
        print(f"   Subcategories: {len(project.subcategories)}")
    else:
        print("❌ Failed to seed AI dataset")

if __name__ == "__main__":
    seed_ai_dataset()
