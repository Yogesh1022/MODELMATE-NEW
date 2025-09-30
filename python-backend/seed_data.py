#!/usr/bin/env python3
"""
Data seeding script for SDLC Dashboard
Seeds the database with sample projects from the uploaded JSON data
"""

import json
import os
import sys
from datetime import datetime
from config.database import init_db, get_db
from models.projects import Project
from models.user import User

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def load_sample_projects():
    """Load sample projects from the uploaded JSON file"""
    try:
        # Try to find the JSON file in various locations
        possible_paths = [
            '../upload/data_analyst_project_dataset.json',
            '../../upload/data_analyst_project_dataset.json',
            '/home/ubuntu/upload/data_analyst_project_dataset.json'
        ]
        
        json_data = None
        for path in possible_paths:
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    json_data = json.load(f)
                print(f"Loaded data from: {path}")
                break
        
        if json_data is None:
            print("Sample JSON file not found, using default projects")
            return get_default_projects()
        
        # Convert JSON data to Project format
        projects = []
        for item in json_data:
            if isinstance(item, dict) and 'name' in item:
                # Map the JSON structure to our Project model
                project_data = {
                    'name': item.get('name', 'Untitled Project'),
                    'category': item.get('category', 'AI'),
                    'description': item.get('description', 'No description available'),
                    'idea': item.get('idea', item.get('description', 'No idea specified')[:200]),
                    'sdlc': item.get('sdlc', get_default_sdlc()),
                    'diagrams': item.get('diagrams', get_default_diagrams())
                }
                projects.append(project_data)
        
        return projects
        
    except Exception as e:
        print(f"Error loading sample projects: {e}")
        return get_default_projects()

def get_default_projects():
    """Get default sample projects if JSON file is not available"""
    return [
        {
            'name': 'AI-Powered Chatbot for Customer Service',
            'category': 'AI',
            'description': 'An intelligent chatbot system that uses natural language processing to handle customer inquiries, provide automated responses, and escalate complex issues to human agents. The system learns from interactions to improve response quality over time.',
            'idea': 'Create a smart customer service chatbot that can handle 80% of common customer queries automatically.',
            'sdlc': {
                'requirements': 'Gather customer service scenarios, define chatbot capabilities, and specify integration requirements with existing systems.',
                'design': 'Design conversational flows, NLP pipeline architecture, and user interface for both customers and administrators.',
                'implementation': 'Develop the chatbot using NLP frameworks, implement training pipeline, and create web interface.',
                'testing': 'Test conversation accuracy, load testing for concurrent users, and validate integration with customer service systems.',
                'deployment': 'Deploy to cloud infrastructure with auto-scaling, set up monitoring and logging systems.',
                'maintenance': 'Monitor chatbot performance, retrain models with new data, and update conversation flows based on feedback.'
            },
            'diagrams': {
                'class': 'Main classes include ChatBot, NLPProcessor, ConversationManager, UserSession, and IntentClassifier with their relationships.',
                'sequence': 'User sends message, system processes with NLP, determines intent, generates response, and logs interaction.',
                'flowchart': 'Message received → Intent classification → Response generation → Human escalation if needed → Response delivery.',
                'use_case': 'Actors: Customer, Admin, Support Agent. Use cases: Ask Question, Get Automated Response, Escalate to Human, Manage Bot Settings.',
                'erd': 'Entities: User, Conversation, Message, Intent, Response with relationships showing conversation history and intent mapping.'
            }
        },
        {
            'name': 'Machine Learning Model for Predictive Analytics',
            'category': 'ML',
            'description': 'A comprehensive machine learning platform that analyzes historical data to predict future trends, customer behavior, and business outcomes. Includes data preprocessing, model training, validation, and deployment capabilities.',
            'idea': 'Build a predictive analytics platform that helps businesses make data-driven decisions using machine learning.',
            'sdlc': {
                'requirements': 'Define prediction targets, data sources, accuracy requirements, and integration needs with business systems.',
                'design': 'Design ML pipeline architecture, data flow, model selection strategy, and user dashboard interface.',
                'implementation': 'Implement data preprocessing, model training pipeline, evaluation metrics, and prediction API.',
                'testing': 'Validate model accuracy, test data pipeline robustness, and perform integration testing with business systems.',
                'deployment': 'Deploy ML models to production, set up automated retraining, and implement monitoring dashboards.',
                'maintenance': 'Monitor model performance, retrain with new data, and update features based on business needs.'
            },
            'diagrams': {
                'class': 'Classes include DataProcessor, ModelTrainer, PredictionEngine, ModelEvaluator, and APIHandler.',
                'sequence': 'Data ingestion → Preprocessing → Model training → Validation → Deployment → Prediction serving.',
                'flowchart': 'Raw data → Data cleaning → Feature engineering → Model training → Evaluation → Deployment → Monitoring.',
                'use_case': 'Actors: Data Scientist, Business User, System Admin. Use cases: Train Model, Make Predictions, View Analytics, Manage Data.',
                'erd': 'Entities: Dataset, Model, Prediction, User, TrainingJob with relationships for model versioning and prediction history.'
            }
        },
        {
            'name': 'Cybersecurity Threat Detection System',
            'category': 'Cyber',
            'description': 'An advanced cybersecurity system that monitors network traffic, detects anomalies, identifies potential threats, and provides real-time alerts. Uses machine learning for pattern recognition and behavioral analysis.',
            'idea': 'Create a proactive cybersecurity system that can detect and respond to threats in real-time.',
            'sdlc': {
                'requirements': 'Define threat types to detect, network monitoring scope, alert mechanisms, and compliance requirements.',
                'design': 'Design monitoring architecture, threat detection algorithms, alert system, and security dashboard.',
                'implementation': 'Develop network monitoring agents, implement ML-based threat detection, and create alert management system.',
                'testing': 'Test threat detection accuracy, validate alert systems, and perform penetration testing.',
                'deployment': 'Deploy monitoring infrastructure, configure security policies, and set up incident response procedures.',
                'maintenance': 'Update threat signatures, tune detection algorithms, and maintain security patches.'
            },
            'diagrams': {
                'class': 'Classes include ThreatDetector, NetworkMonitor, AlertManager, SecurityAnalyzer, and IncidentHandler.',
                'sequence': 'Network traffic → Monitoring → Anomaly detection → Threat analysis → Alert generation → Response action.',
                'flowchart': 'Traffic capture → Pattern analysis → Threat scoring → Alert threshold → Notification → Response.',
                'use_case': 'Actors: Security Analyst, System Admin, CISO. Use cases: Monitor Network, Detect Threats, Manage Alerts, Generate Reports.',
                'erd': 'Entities: NetworkEvent, ThreatSignature, Alert, User, IncidentReport with relationships for threat correlation.'
            }
        }
    ]

def get_default_sdlc():
    """Get default SDLC phases"""
    return {
        'requirements': 'Analyze and document system requirements, user needs, and functional specifications.',
        'design': 'Create system architecture, user interface designs, and technical specifications.',
        'implementation': 'Develop the software according to design specifications using appropriate technologies.',
        'testing': 'Perform unit testing, integration testing, and user acceptance testing to ensure quality.',
        'deployment': 'Deploy the system to production environment and configure necessary infrastructure.',
        'maintenance': 'Provide ongoing support, bug fixes, and feature enhancements based on user feedback.'
    }

def get_default_diagrams():
    """Get default diagram descriptions"""
    return {
        'class': 'Define main classes, their attributes, methods, and relationships in the system.',
        'sequence': 'Show the interaction flow between different components and actors over time.',
        'flowchart': 'Illustrate the process flow, decision points, and system workflow.',
        'use_case': 'Define actors, their interactions with the system, and main use cases.',
        'erd': 'Model the data entities, their attributes, and relationships in the database.'
    }

def create_admin_user():
    """Create a default admin user"""
    try:
        # Check if admin user already exists
        admin_user = User.find_by_email('admin@sdlc-dashboard.com')
        if admin_user:
            print("Admin user already exists")
            return admin_user
        
        # Create admin user
        admin_user = User(
            email='admin@sdlc-dashboard.com',
            password='Admin123!@#',  # This will be hashed automatically
            role='admin'
        )
        
        admin_user.save()
        print("Created admin user: admin@sdlc-dashboard.com (password: Admin123!@#)")
        return admin_user
        
    except Exception as e:
        print(f"Error creating admin user: {e}")
        return None

def seed_projects(admin_user_id=None):
    """Seed the database with sample projects"""
    try:
        db = get_db()
        
        # Check if projects already exist
        existing_count = db.projects.count_documents({})
        if existing_count > 0:
            print(f"Database already has {existing_count} projects. Skipping seeding.")
            return
        
        # Load sample projects
        sample_projects = load_sample_projects()
        
        print(f"Seeding {len(sample_projects)} projects...")
        
        seeded_count = 0
        for project_data in sample_projects:
            try:
                # Create project instance
                project = Project(
                    name=project_data['name'],
                    category=project_data['category'],
                    description=project_data['description'],
                    idea=project_data['idea'],
                    sdlc=project_data['sdlc'],
                    diagrams=project_data['diagrams']
                )
                
                # Set additional properties
                project.created_by = admin_user_id
                project.is_generated = False
                project.generate_tags()
                
                # Save project
                project.save()
                seeded_count += 1
                print(f"✓ Seeded project: {project.name}")
                
            except Exception as e:
                print(f"✗ Failed to seed project {project_data['name']}: {e}")
        
        print(f"Successfully seeded {seeded_count} projects")
        
    except Exception as e:
        print(f"Error seeding projects: {e}")

def main():
    """Main seeding function"""
    try:
        print("Starting database seeding...")
        
        # Initialize database connection
        mongo_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/sdlc_dashboard')
        init_db(mongo_uri)
        
        # Create admin user
        admin_user = create_admin_user()
        admin_user_id = str(admin_user._id) if admin_user else None
        
        # Seed projects
        seed_projects(admin_user_id)
        
        print("Database seeding completed successfully!")
        
    except Exception as e:
        print(f"Error during seeding: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()

