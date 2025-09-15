import re
from typing import List, Dict, Any

class ClassDiagramGenerator:
    def __init__(self):
        self.classes = []
        self.relationships = []
    
    def generate_from_description(self, description: str, project_name: str = "Project") -> str:
        """Generate PlantUML class diagram from text description"""
        try:
            # Parse the description to extract classes and relationships
            self._parse_description(description)
            
            # Generate PlantUML code
            plantuml_code = self._generate_plantuml(project_name)
            
            return plantuml_code
            
        except Exception as e:
            raise Exception(f"Failed to generate class diagram: {str(e)}")
    
    def _parse_description(self, description: str):
        """Parse description to extract classes and relationships"""
        self.classes = []
        self.relationships = []
        
        # Common class-related keywords
        class_keywords = ['class', 'entity', 'model', 'component', 'service', 'controller', 'manager']
        
        # Split description into sentences
        sentences = re.split(r'[.!?]+', description)
        
        for sentence in sentences:
            sentence = sentence.strip().lower()
            if not sentence:
                continue
            
            # Look for class mentions
            for keyword in class_keywords:
                if keyword in sentence:
                    self._extract_classes_from_sentence(sentence)
            
            # Look for relationships
            self._extract_relationships_from_sentence(sentence)
        
        # If no classes found, create some based on common patterns
        if not self.classes:
            self._generate_default_classes(description)
    
    def _extract_classes_from_sentence(self, sentence: str):
        """Extract class names from a sentence"""
        # Look for patterns like "User class", "Product entity", etc.
        patterns = [
            r'(\w+)\s+(?:class|entity|model|component|service|controller)',
            r'(?:class|entity|model|component|service|controller)\s+(\w+)',
            r'(\w+)\s+(?:has|contains|manages|handles)',
            r'(?:create|manage|handle)\s+(\w+)'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, sentence)
            for match in matches:
                class_name = match.capitalize()
                if class_name not in [c['name'] for c in self.classes]:
                    self.classes.append({
                        'name': class_name,
                        'attributes': [],
                        'methods': []
                    })
    
    def _extract_relationships_from_sentence(self, sentence: str):
        """Extract relationships from a sentence"""
        relationship_patterns = [
            (r'(\w+)\s+(?:inherits?|extends?)\s+(\w+)', 'inheritance'),
            (r'(\w+)\s+(?:has|contains?|owns?)\s+(\w+)', 'composition'),
            (r'(\w+)\s+(?:uses?|utilizes?)\s+(\w+)', 'dependency'),
            (r'(\w+)\s+(?:associates?|relates?)\s+(?:with\s+)?(\w+)', 'association')
        ]
        
        for pattern, relationship_type in relationship_patterns:
            matches = re.findall(pattern, sentence)
            for match in matches:
                from_class = match[0].capitalize()
                to_class = match[1].capitalize()
                
                # Ensure both classes exist
                if from_class not in [c['name'] for c in self.classes]:
                    self.classes.append({
                        'name': from_class,
                        'attributes': [],
                        'methods': []
                    })
                
                if to_class not in [c['name'] for c in self.classes]:
                    self.classes.append({
                        'name': to_class,
                        'attributes': [],
                        'methods': []
                    })
                
                self.relationships.append({
                    'from': from_class,
                    'to': to_class,
                    'type': relationship_type
                })
    
    def _generate_default_classes(self, description: str):
        """Generate default classes if none were found"""
        # Extract nouns that might be classes
        words = re.findall(r'\b[A-Z][a-z]+\b', description)
        
        # Common class suffixes/prefixes
        class_indicators = ['Manager', 'Service', 'Controller', 'Model', 'Entity', 'Handler', 'Processor']
        
        potential_classes = []
        
        # Add words that look like class names
        for word in words:
            if (word.endswith(('er', 'or', 'Manager', 'Service', 'Controller')) or 
                word in class_indicators or
                len(word) > 3):
                potential_classes.append(word)
        
        # Remove duplicates and take first 5
        unique_classes = list(set(potential_classes))[:5]
        
        if not unique_classes:
            # Fallback to generic classes
            unique_classes = ['MainClass', 'DataModel', 'ServiceLayer']
        
        for class_name in unique_classes:
            self.classes.append({
                'name': class_name,
                'attributes': self._generate_default_attributes(class_name),
                'methods': self._generate_default_methods(class_name)
            })
    
    def _generate_default_attributes(self, class_name: str) -> List[str]:
        """Generate default attributes for a class"""
        common_attributes = {
            'User': ['id', 'name', 'email', 'createdAt'],
            'Product': ['id', 'name', 'price', 'description'],
            'Order': ['id', 'userId', 'total', 'status'],
            'Service': ['name', 'status', 'config'],
            'Manager': ['instance', 'initialized'],
            'Controller': ['request', 'response'],
            'Model': ['id', 'data', 'isValid']
        }
        
        # Check if class name matches any pattern
        for key, attrs in common_attributes.items():
            if key.lower() in class_name.lower():
                return attrs
        
        # Default attributes
        return ['id', 'name', 'status']
    
    def _generate_default_methods(self, class_name: str) -> List[str]:
        """Generate default methods for a class"""
        common_methods = {
            'User': ['login()', 'logout()', 'updateProfile()'],
            'Product': ['getPrice()', 'updateStock()', 'getDetails()'],
            'Order': ['addItem()', 'calculateTotal()', 'processPayment()'],
            'Service': ['start()', 'stop()', 'getStatus()'],
            'Manager': ['initialize()', 'manage()', 'cleanup()'],
            'Controller': ['handleRequest()', 'validateInput()', 'sendResponse()'],
            'Model': ['save()', 'load()', 'validate()']
        }
        
        # Check if class name matches any pattern
        for key, methods in common_methods.items():
            if key.lower() in class_name.lower():
                return methods
        
        # Default methods
        return ['create()', 'update()', 'delete()']
    
    def _generate_plantuml(self, project_name: str) -> str:
        """Generate PlantUML code for the class diagram"""
        plantuml_lines = [
            '@startuml',
            f'title {project_name} - Class Diagram',
            '!theme plain',
            'skinparam classAttributeIconSize 0',
            ''
        ]
        
        # Add classes
        for class_info in self.classes:
            plantuml_lines.append(f'class {class_info["name"]} {{')
            
            # Add attributes
            for attr in class_info['attributes']:
                plantuml_lines.append(f'  -{attr}')
            
            if class_info['attributes'] and class_info['methods']:
                plantuml_lines.append('  --')
            
            # Add methods
            for method in class_info['methods']:
                plantuml_lines.append(f'  +{method}')
            
            plantuml_lines.append('}')
            plantuml_lines.append('')
        
        # Add relationships
        for rel in self.relationships:
            if rel['type'] == 'inheritance':
                plantuml_lines.append(f'{rel["from"]} --|> {rel["to"]}')
            elif rel['type'] == 'composition':
                plantuml_lines.append(f'{rel["from"]} *-- {rel["to"]}')
            elif rel['type'] == 'dependency':
                plantuml_lines.append(f'{rel["from"]} ..> {rel["to"]}')
            else:  # association
                plantuml_lines.append(f'{rel["from"]} -- {rel["to"]}')
        
        plantuml_lines.append('')
        plantuml_lines.append('@enduml')
        
        return '\n'.join(plantuml_lines)

