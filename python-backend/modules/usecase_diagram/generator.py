import re
from typing import List, Dict, Any

class UseCaseDiagramGenerator:
    def __init__(self):
        self.actors = []
        self.use_cases = []
        self.relationships = []
    
    def generate_from_description(self, description: str, project_name: str = "Project") -> str:
        """Generate PlantUML use case diagram from text description"""
        try:
            # Parse the description to extract actors, use cases, and relationships
            self._parse_description(description)
            
            # Generate PlantUML code
            plantuml_code = self._generate_plantuml(project_name)
            
            return plantuml_code
            
        except Exception as e:
            raise Exception(f"Failed to generate use case diagram: {str(e)}")
    
    def _parse_description(self, description: str):
        """Parse description to extract actors, use cases, and relationships"""
        self.actors = []
        self.use_cases = []
        self.relationships = []
        
        # Split description into sentences
        sentences = re.split(r'[.!?]+', description)
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            
            # Extract actors, use cases, and relationships
            self._extract_actors_from_sentence(sentence)
            self._extract_use_cases_from_sentence(sentence)
            self._extract_relationships_from_sentence(sentence)
        
        # If no actors found, create some based on common patterns
        if not self.actors:
            self._generate_default_actors(description)
        
        # If no use cases found, create some based on common patterns
        if not self.use_cases:
            self._generate_default_use_cases(description)
        
        # Generate relationships if none found
        if not self.relationships:
            self._generate_default_relationships()
    
    def _extract_actors_from_sentence(self, sentence: str):
        """Extract actor names from a sentence"""
        # Common actor patterns
        actor_patterns = [
            r'\b(User|Admin|Customer|Client|Manager|Operator|Guest|Member)\b',
            r'\b([A-Z][a-z]+(?:User|Admin|Manager|Operator))\b',
            r'(?:The\s+)?([A-Z][a-z]+)\s+(?:can|will|should|must|may)\s+',
            r'(?:As\s+(?:a|an)\s+)([A-Z][a-z]+)'
        ]
        
        for pattern in actor_patterns:
            matches = re.findall(pattern, sentence, re.IGNORECASE)
            for match in matches:
                actor_name = match if isinstance(match, str) else match[0] if match else None
                if actor_name and actor_name.lower() not in ['system', 'application']:
                    actor_name = actor_name.capitalize()
                    if actor_name not in self.actors:
                        self.actors.append(actor_name)
    
    def _extract_use_cases_from_sentence(self, sentence: str):
        """Extract use case names from a sentence"""
        # Use case patterns (actions/verbs)
        use_case_patterns = [
            r'(?:can|will|should|must|may)\s+((?:create|manage|view|edit|delete|update|add|remove|login|logout|register|search|browse|purchase|order|pay|submit|approve|reject|cancel|process|generate|export|import|backup|restore|configure|setup|install|uninstall|download|upload|send|receive|notify|alert|validate|verify|authenticate|authorize)\s+\w+)',
            r'(?:to\s+)?((?:create|manage|view|edit|delete|update|add|remove|login|logout|register|search|browse|purchase|order|pay|submit|approve|reject|cancel|process|generate|export|import|backup|restore|configure|setup|install|uninstall|download|upload|send|receive|notify|alert|validate|verify|authenticate|authorize)\s+\w+)',
            r'(?:The\s+system\s+(?:allows|enables|provides|supports)\s+)([^.]+)',
        ]
        
        for pattern in use_case_patterns:
            matches = re.findall(pattern, sentence, re.IGNORECASE)
            for match in matches:
                use_case = match.strip()
                if use_case and len(use_case.split()) <= 4:  # Keep use cases concise
                    use_case = ' '.join(word.capitalize() for word in use_case.split())
                    if use_case not in self.use_cases:
                        self.use_cases.append(use_case)
    
    def _extract_relationships_from_sentence(self, sentence: str):
        """Extract relationships between actors and use cases"""
        # Look for patterns that connect actors to use cases
        for actor in self.actors:
            for use_case in self.use_cases:
                # Check if actor and use case appear in the same sentence
                if (actor.lower() in sentence.lower() and 
                    any(word in sentence.lower() for word in use_case.lower().split())):
                    
                    relationship = {
                        'actor': actor,
                        'use_case': use_case,
                        'type': 'association'
                    }
                    
                    if relationship not in self.relationships:
                        self.relationships.append(relationship)
    
    def _generate_default_actors(self, description: str):
        """Generate default actors if none were found"""
        # Look for capitalized words that might be actors
        words = re.findall(r'\b[A-Z][a-z]+\b', description)
        
        # Common actor types
        common_actors = ['User', 'Admin', 'Customer', 'Manager', 'Guest']
        
        # Add words that look like actors
        potential_actors = []
        for word in words:
            if (word.endswith(('User', 'Admin', 'Manager', 'Operator', 'Customer')) or 
                word in common_actors):
                potential_actors.append(word)
        
        # Remove duplicates and take first 3
        unique_actors = list(set(potential_actors))[:3]
        
        if not unique_actors:
            # Fallback to generic actors
            unique_actors = ['User', 'Admin']
        
        self.actors = unique_actors
    
    def _generate_default_use_cases(self, description: str):
        """Generate default use cases if none were found"""
        # Common use case verbs
        action_words = [
            'login', 'logout', 'register', 'create', 'view', 'edit', 'delete', 
            'update', 'search', 'browse', 'manage', 'configure', 'process'
        ]
        
        # Look for action words in description
        found_actions = []
        for word in action_words:
            if word in description.lower():
                found_actions.append(word.capitalize())
        
        # Create use cases from found actions
        if found_actions:
            self.use_cases = found_actions[:6]  # Limit to 6 use cases
        else:
            # Fallback to generic use cases
            self.use_cases = ['Login', 'View Data', 'Manage Settings', 'Process Request']
    
    def _generate_default_relationships(self):
        """Generate default relationships between actors and use cases"""
        # Create relationships between all actors and use cases
        for actor in self.actors:
            for use_case in self.use_cases:
                # Create some logical associations
                if (actor.lower() == 'admin' and 
                    any(word in use_case.lower() for word in ['manage', 'configure', 'delete', 'update'])):
                    self.relationships.append({
                        'actor': actor,
                        'use_case': use_case,
                        'type': 'association'
                    })
                elif (actor.lower() in ['user', 'customer', 'guest'] and 
                      any(word in use_case.lower() for word in ['view', 'search', 'browse', 'login'])):
                    self.relationships.append({
                        'actor': actor,
                        'use_case': use_case,
                        'type': 'association'
                    })
                elif len(self.relationships) < len(self.actors) * 2:  # Ensure minimum relationships
                    self.relationships.append({
                        'actor': actor,
                        'use_case': use_case,
                        'type': 'association'
                    })
    
    def _generate_plantuml(self, project_name: str) -> str:
        """Generate PlantUML code for the use case diagram"""
        plantuml_lines = [
            '@startuml',
            f'title {project_name} - Use Case Diagram',
            '!theme plain',
            'left to right direction',
            'skinparam packageStyle rectangle',
            ''
        ]
        
        # Add actors
        for actor in self.actors:
            plantuml_lines.append(f'actor {actor}')
        
        plantuml_lines.append('')
        
        # Add use cases in a package
        plantuml_lines.append(f'rectangle "{project_name} System" {{')
        
        for use_case in self.use_cases:
            # Clean use case name for PlantUML
            clean_name = use_case.replace(' ', '_')
            plantuml_lines.append(f'  usecase ({clean_name}) as "{use_case}"')
        
        plantuml_lines.append('}')
        plantuml_lines.append('')
        
        # Add relationships
        for relationship in self.relationships:
            actor = relationship['actor']
            use_case = relationship['use_case']
            clean_use_case = use_case.replace(' ', '_')
            
            plantuml_lines.append(f'{actor} --> ({clean_use_case})')
        
        plantuml_lines.append('')
        plantuml_lines.append('@enduml')
        
        return '\n'.join(plantuml_lines)

