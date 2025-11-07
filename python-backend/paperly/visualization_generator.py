import json
from typing import Dict, Any, List

class VisualizationGenerator:
    """Generates workflow diagrams and visualizations for project plans"""
    
    def __init__(self):
        pass
    
    def generate_diagrams(self, project_plan: Dict[str, Any]) -> Dict[str, str]:
        """
        Generate various project diagrams
        
        Args:
            project_plan: Complete project plan
            
        Returns:
            Dictionary of diagram names and their content
        """
        diagrams = {}
        
        # Generate Gantt chart (PlantUML)
        diagrams['gantt_chart.puml'] = self._generate_gantt_chart_plantuml(project_plan)
        
        # Generate workflow diagram (PlantUML)
        diagrams['workflow_diagram.puml'] = self._generate_workflow_diagram_plantuml(project_plan)
        
        # Generate system architecture (PlantUML)
        diagrams['architecture_diagram.puml'] = self._generate_architecture_diagram_plantuml(project_plan)
        
        # Generate phase flowchart (PlantUML)
        diagrams['phase_flowchart.puml'] = self._generate_phase_flowchart_plantuml(project_plan)
        
        return diagrams
    
    def _generate_gantt_chart_plantuml(self, project_plan: Dict[str, Any]) -> str:
        """Generate PlantUML Gantt chart"""
        phases = project_plan.get('phases', [])
        
        puml = """@startgantt
Project starts the 1st day of month 1
"""
        for i, phase in enumerate(phases):
            phase_name = phase.get('name', f'Phase {i+1}')
            duration = int(phase.get('duration', '1').split()[0])  # Extract number of months
            puml += f"[{phase_name}] lasts {duration} months\n"
        puml += "@endgantt"
        return puml
    
    def _generate_workflow_diagram_plantuml(self, project_plan: Dict[str, Any]) -> str:
        """Generate workflow diagram using PlantUML"""
        phases = project_plan.get('phases', [])
        
        puml = "@startuml\nstart\n"
        for i, phase in enumerate(phases):
            phase_name = phase.get('name', f'Phase {i+1}')
            puml += f":{phase_name};\n"
        puml += "stop\n@enduml"
        return puml
    
    def _generate_architecture_diagram_plantuml(self, project_plan: Dict[str, Any]) -> str:
        """Generate system architecture diagram using PlantUML"""
        architecture = project_plan.get('architecture', {})
        
        puml = "@startuml\npackage \"System Architecture\" {\n"
        for component, description in architecture.items():
            puml += f'component "{component.title()}" as {component.upper().replace(" ", "_")}\n'
        puml += "}\n@enduml"
        return puml
    
    def _generate_phase_flowchart_plantuml(self, project_plan: Dict[str, Any]) -> str:
        """Generate detailed phase flowchart using PlantUML"""
        phases = project_plan.get('phases', [])
        
        puml = "@startuml\nstart\n"
        for i, phase in enumerate(phases):
            phase_name = phase.get('name', f'Phase {i+1}')
            puml += f":{phase_name} Planning;\n"
            puml += f":{phase_name} Execution;\n"
            puml += f":{phase_name} Review;\n"
        puml += "stop\n@enduml"
        return puml
    
    def generate_html_report(self, project_plan: Dict[str, Any], diagrams: Dict[str, str]) -> str:
        """Generate HTML report with embedded diagrams"""
        html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Project Implementation Plan</title>
    <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        .diagram {{ margin: 20px 0; }}
        .phase {{ background: #f5f5f5; padding: 15px; margin: 10px 0; border-radius: 5px; }}
        h1, h2, h3 {{ color: #2c3e50; }}
    </style>
</head>
<body>
    <h1>Project Implementation Plan</h1>
    
    <h2>Project Timeline</h2>
    <div class="diagram mermaid">
{diagrams.get('gantt_chart.md', '')}
    </div>
    
    <h2>Workflow Diagram</h2>
    <div class="diagram mermaid">
{diagrams.get('workflow_diagram.md', '')}
    </div>
    
    <h2>System Architecture</h2>
    <div class="diagram mermaid">
{diagrams.get('architecture_diagram.md', '')}
    </div>
    
    <h2>Implementation Phases</h2>
"""
        
        # Add phase details
        phases = project_plan.get('phases', [])
        for i, phase in enumerate(phases, 1):
            html += f"""
    <div class="phase">
        <h3>Phase {i}: {phase.get('name', '')}</h3>
        <p><strong>Duration:</strong> {phase.get('duration', '')}</p>
        <p><strong>Objectives:</strong> {phase.get('objectives', '')}</p>
        <h4>Key Tasks:</h4>
        <ul>
"""
            for task in phase.get('tasks', []):
                html += f"            <li>{task}</li>\n"
            
            html += """        </ul>
    </div>
"""
        
        html += """
    <script>
        mermaid.initialize({startOnLoad:true});
    </script>
</body>
</html>"""
        
        return html
