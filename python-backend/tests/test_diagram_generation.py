import unittest
import json
import os
from unittest.mock import patch, MagicMock
from bson import ObjectId
from fastapi import FastAPI
from fastapi.testclient import TestClient
from api.diagrams import diagrams_router
from modules.diagram_generator.diagram_generator import generate_diagram, generate_single_diagram_for_project
from models.projects import Project
from config.database import get_db

# Create a FastAPI app for testing
app = FastAPI()
app.include_router(diagrams_router)

class TestDiagramGeneration(unittest.TestCase):
    def setUp(self):
        # Set up test client with the FastAPI app
        self.client = TestClient(app, raise_server_exceptions=False)
        
        # Load test data
        with open('../data/iot_projects_dataset.json', 'r') as f:
            self.test_data = json.load(f)
            
        # Get first project for testing
        self.test_project = self.test_data['projects'][0]
        
        # Set up mock project data
        # Create a valid MongoDB ObjectId for testing
        self.test_object_id = ObjectId()
        self.mock_project = {
            '_id': str(self.test_object_id),  # Convert ObjectId to string for JSON serialization
            'id': str(self.test_object_id),  # Add 'id' field to match find_one query
            'name': 'IoT Smart Home System',
            'category': 'IoT',  # Using a valid category
            'description': 'A comprehensive smart home system that integrates various IoT devices and sensors for home automation. The system provides real-time monitoring and control of household devices.',
            'idea': 'Create a centralized IoT platform for home automation and monitoring',
            'diagrams': {
                'class': 'Initial class diagram',
                'sequence': 'Initial sequence diagram',
                'flowchart': 'Initial flowchart',
                'use_case': 'Initial use case diagram',
                'erd': 'Initial ERD'
            },
            'sdlc': {
                'requirements': 'Test requirements',
                'design': 'Test design',
                'implementation': 'Test implementation',
                'testing': 'Test testing phase',
                'deployment': 'Test deployment',
                'maintenance': 'Test maintenance'
            }
        }
        
        # Create mock database
        self.mock_db = MagicMock()
        self.mock_db.projects = MagicMock()
        self.mock_db.projects.find_one.return_value = self.mock_project
        
        # Set up the database mock
        self.patcher = patch('models.projects.get_db', return_value=self.mock_db)
        self.patcher.start()
        
    def tearDown(self):
        self.patcher.stop()
        
    def test_dataset_loading(self):
        """Test if the IoT dataset can be loaded properly"""
        self.assertIsNotNone(self.test_data)
        self.assertIn('projects', self.test_data)
        self.assertGreater(len(self.test_data['projects']), 0)
        
    @patch('api.diagrams.ollama_service')
    def test_generate_class_diagram(self, mock_ollama):
        """Test generating a class diagram for a project"""
        # Create a mock async response
        async def mock_async_response(*args, **kwargs):
            return "Mock diagram content"
        mock_ollama.chat.side_effect = mock_async_response

        test_request = {
            "file_id": "test_file",
            "project_id": str(self.test_object_id),  # Use the valid ObjectId string
            "diagram_type": "class",
            "custom_prompt": "Include all components and their relationships"
        }
        
        response = self.client.post("/generate", json=test_request)
        self.assertEqual(response.status_code, 200)
        self.assertIn('content', response.json())
        self.assertIn('diagram_type', response.json())
        mock_ollama.chat.assert_called_once()
        
    @patch('api.diagrams.ollama_service')
    def test_generate_sequence_diagram(self, mock_ollama):
        """Test generating a sequence diagram for a project"""
        # Create a mock async response
        async def mock_async_response(*args, **kwargs):
            return "Mock sequence diagram content"
        mock_ollama.chat.side_effect = mock_async_response
        
        test_request = {
            "file_id": "test_file",
            "project_id": str(self.test_object_id),  # Use the valid ObjectId string
            "diagram_type": "sequence",
            "custom_prompt": "Show main system interactions"
        }
        
        response = self.client.post("/generate", json=test_request)
        self.assertEqual(response.status_code, 200)
        self.assertIn('content', response.json())
        mock_ollama.chat.assert_called_once()
        
    def test_invalid_diagram_type(self):
        """Test handling of invalid diagram type"""
        test_request = {
            "file_id": "test_file",
            "project_id": str(self.test_object_id),  # Use the valid ObjectId string
            "diagram_type": "invalid_type",
        }
        
        response = self.client.post("/generate", json=test_request)
        # The test expects a 400 error for invalid diagram type
        self.assertEqual(response.status_code, 400)
        self.assertIn("Invalid diagram type", response.json()["detail"])
        
    def test_generate_diagram_image(self):
        """Test generating actual PNG diagram"""
        # Test basic PlantUML diagram generation
        test_uml = """
        @startuml
        class TestClass {
            +testMethod()
        }
        @enduml
        """
        output_path = generate_diagram(test_uml, "test_diagram.png")
        self.assertTrue(os.path.exists(output_path))
        
    def test_project_specific_diagrams(self):
        """Test generating diagrams for different project categories"""
        categories = self.test_data['iot_subcategories'].keys()
        
        for category in list(categories)[:1]:  # Test with first category
            projects = [p for p in self.test_data['projects'] if p['category'] == category]
            if projects:
                test_project = projects[0]
                test_request = {
                    "file_id": "test_file",
                    "project_id": test_project['id'],
                    "diagram_type": "class",
                    "custom_prompt": f"Generate diagram for {category} category"
                }
                
                response = self.client.post("/generate", json=test_request)
                self.assertEqual(response.status_code, 200)
                self.assertIn('content', response.json())

if __name__ == '__main__':
    unittest.main()