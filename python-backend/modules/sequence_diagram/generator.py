import re
from typing import List, Dict, Any, Tuple

class SequenceDiagramGenerator:
    def __init__(self):
        self.actors = []
        self.interactions = []
    
    def generate_from_description(self, description: str, project_name: str = "Project") -> str:
        """Generate PlantUML sequence diagram from text description"""
        try:
            # Parse the description to extract actors and interactions
            self._parse_description(description)
            
            # Generate PlantUML code
            plantuml_code = self._generate_plantuml(project_name)
            
            return plantuml_code
            
        except Exception as e:
            raise Exception(f"Failed to generate sequence diagram: {str(e)}")
    
    def _parse_description(self, description: str):
        """Parse description to extract actors and interactions"""
        self.actors = []
        self.interactions = []
        
        # Split description into sentences
        sentences = re.split(r'[.!?]+', description)
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            
            # Extract actors and interactions
            self._extract_actors_from_sentence(sentence)
            self._extract_interactions_from_sentence(sentence)
        
        # If no actors found, create some based on common patterns
        if not self.actors:
            self._generate_default_actors(description)
        
        # If no interactions found, create some based on actors
        if not self.interactions:
            self._generate_default_interactions()
    
    def _extract_actors_from_sentence(self, sentence: str):
        """Extract actor names from a sentence"""
        # Common actor patterns
        actor_patterns = [
            r'\b(User|Admin|Customer|Client|Server|Database|System|Service|API|Controller|Manager)\b',
            r'\b([A-Z][a-z]+(?:Service|Controller|Manager|Handler|Processor))\b',
            r'\b([A-Z][a-z]+)\s+(?:sends?|receives?|calls?|requests?|responds?)',
            r'(?:sends?|receives?|calls?|requests?|responds?)\s+(?:to|from)\s+([A-Z][a-z]+)'
        ]
        
        for pattern in actor_patterns:
            matches = re.findall(pattern, sentence)
            for match in matches:
                actor_name = match if isinstance(match, str) else match[0] if match else None
                if actor_name and actor_name not in self.actors:
                    self.actors.append(actor_name)
    
    def _extract_interactions_from_sentence(self, sentence: str):
        """Extract interactions from a sentence"""
        # Interaction patterns
        interaction_patterns = [
            (r'(\w+)\s+(?:sends?|calls?|requests?)\s+(\w+)(?:\s+to\s+(\w+))?', 'sync'),
            (r'(\w+)\s+(?:receives?|gets?)\s+(\w+)(?:\s+from\s+(\w+))?', 'response'),
            (r'(\w+)\s+(?:notifies?|alerts?)\s+(\w+)', 'async'),
            (r'(\w+)\s+(?:validates?|checks?)\s+(\w+)', 'sync'),
            (r'(\w+)\s+(?:processes?|handles?)\s+(\w+)', 'sync')
        ]
        
        for pattern, interaction_type in interaction_patterns:
            matches = re.findall(pattern, sentence)
            for match in matches:
                if len(match) >= 2:
                    from_actor = match[0]
                    message = match[1]
                    to_actor = match[2] if len(match) > 2 and match[2] else None
                    
                    # If no explicit 'to' actor, try to infer from context
                    if not to_actor:
                        # Look for other actors in the sentence
                        other_actors = [actor for actor in self.actors if actor != from_actor]
                        if other_actors:
                            to_actor = other_actors[0]
                        else:
                            to_actor = "System"
                    
                    # Ensure actors exist
                    if from_actor not in self.actors:
                        self.actors.append(from_actor)
                    if to_actor not in self.actors:
                        self.actors.append(to_actor)
                    
                    self.interactions.append({
                        'from': from_actor,
                        'to': to_actor,
                        'message': message,
                        'type': interaction_type
                    })
    
    def _generate_default_actors(self, description: str):
        """Generate default actors if none were found"""
        # Look for capitalized words that might be actors
        words = re.findall(r'\b[A-Z][a-z]+\b', description)
        
        # Common actor types
        common_actors = ['User', 'System', 'Database', 'Service', 'API', 'Controller']
        
        # Add words that look like actors
        potential_actors = []
        for word in words:
            if (word.endswith(('Service', 'Controller', 'Manager', 'Handler', 'API')) or 
                word in common_actors or
                len(word) > 3):
                potential_actors.append(word)
        
        # Remove duplicates and take first 4
        unique_actors = list(set(potential_actors))[:4]
        
        if not unique_actors:
            # Fallback to generic actors
            unique_actors = ['User', 'System', 'Database']
        
        self.actors = unique_actors
    
    def _generate_default_interactions(self):
        """Generate default interactions based on actors"""
        if len(self.actors) < 2:
            return
        
        # Create a simple flow between actors
        interactions = [
            {'from': self.actors[0], 'to': self.actors[1], 'message': 'request', 'type': 'sync'},
            {'from': self.actors[1], 'to': self.actors[0], 'message': 'response', 'type': 'response'}
        ]
        
        if len(self.actors) > 2:
            interactions.append({
                'from': self.actors[1], 
                'to': self.actors[2], 
                'message': 'process', 
                'type': 'sync'
            })
            interactions.append({
                'from': self.actors[2], 
                'to': self.actors[1], 
                'message': 'result', 
                'type': 'response'
            })
        
        self.interactions = interactions
    
    def _generate_plantuml(self, project_name: str) -> str:
        """Generate PlantUML code for the sequence diagram"""
        plantuml_lines = [
            '@startuml',
            f'title {project_name} - Sequence Diagram',
            '!theme plain',
            'skinparam sequenceArrowThickness 2',
            'skinparam roundcorner 20',
            'skinparam maxmessagesize 60',
            ''
        ]
        
        # Declare participants
        for actor in self.actors:
            if any(keyword in actor.lower() for keyword in ['user', 'admin', 'customer', 'client']):
                plantuml_lines.append(f'actor {actor}')
            elif any(keyword in actor.lower() for keyword in ['database', 'db']):
                plantuml_lines.append(f'database {actor}')
            elif any(keyword in actor.lower() for keyword in ['system', 'service', 'api']):
                plantuml_lines.append(f'participant {actor}')
            else:
                plantuml_lines.append(f'participant {actor}')
        
        plantuml_lines.append('')
        
        # Add interactions
        for interaction in self.interactions:
            from_actor = interaction['from']
            to_actor = interaction['to']
            message = interaction['message']
            interaction_type = interaction['type']
            
            if interaction_type == 'async':
                arrow = '->'
            elif interaction_type == 'response':
                arrow = '-->'
            else:  # sync
                arrow = '->'
            
            plantuml_lines.append(f'{from_actor} {arrow} {to_actor}: {message}')
        
        plantuml_lines.append('')
        plantuml_lines.append('@enduml')
        
        return '\n'.join(plantuml_lines)

