"""
Comprehensive Diagram Generation Test
Generates all 6 diagram types from IoT dataset project
"""

import json
import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from modules.diagram_generator.diagram_generator import generate_diagram
from modules.class_diagram.generator import generate_class_diagram as gen_class
from modules.sequence_diagram.generator import generate_sequence_diagram as gen_sequence
from modules.usecase_diagram.generator import generate_use_case_diagram as gen_usecase


def load_project_from_dataset():
    """Load Smart Home Automation Hub project from dataset"""
    dataset_path = Path(__file__).parent.parent.parent / "data" / "iot_projects_dataset.json"
    
    with open(dataset_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Find Smart Home Automation Hub project
    for project in data['projects']:
        if project['id'] == 'iot-smart_home-001':
            return project
    
    raise ValueError("Smart Home Automation Hub project not found")


def generate_class_diagram(project_data):
    """Generate Class Diagram"""
    print("🔷 Generating Class Diagram...")
    
    # Extract technologies and features for classes
    technologies = project_data.get('technologies', [])
    features = project_data.get('features', [])
    
    plantuml_code = gen_class(project_data)
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_class_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ Class Diagram generated: {output_path} ({size:,} bytes)")
        return True
    else:
        print(f"❌ Class Diagram generation failed")
        return False


def generate_sequence_diagram(project_data):
    """Generate Sequence Diagram"""
    print("\n🔷 Generating Sequence Diagram...")
    
    plantuml_code = gen_sequence(project_data)
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_sequence_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ Sequence Diagram generated: {output_path} ({size:,} bytes)")
        return True
    else:
        print(f"❌ Sequence Diagram generation failed")
        return False


def generate_usecase_diagram(project_data):
    """Generate Use Case Diagram"""
    print("\n🔷 Generating Use Case Diagram...")
    
    plantuml_code = gen_usecase(project_data)
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_usecase_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ Use Case Diagram generated: {output_path} ({size:,} bytes)")
        return True
    else:
        print(f"❌ Use Case Diagram generation failed")
        return False


def generate_er_diagram(project_data):
    """Generate ER (Entity-Relationship) Diagram"""
    print("\n🔷 Generating ER Diagram...")
    
    title = project_data.get('name', 'Smart Home System')
    
    # Create ER diagram from project structure
    plantuml_code = f"""@startuml
!theme plain
title {title} - Entity Relationship Diagram

' Define entities
entity "User" as user {{
  * user_id : UUID <<PK>>
  --
  username : VARCHAR(100)
  email : VARCHAR(255)
  password_hash : VARCHAR(255)
  created_at : TIMESTAMP
  last_login : TIMESTAMP
}}

entity "Project" as project {{
  * project_id : VARCHAR(50) <<PK>>
  * user_id : UUID <<FK>>
  --
  name : VARCHAR(200)
  description : TEXT
  category : VARCHAR(50)
  subcategory : VARCHAR(50)
  difficulty : VARCHAR(20)
  popularity : FLOAT
  created_at : TIMESTAMP
  updated_at : TIMESTAMP
}}

entity "Device" as device {{
  * device_id : UUID <<PK>>
  * project_id : VARCHAR(50) <<FK>>
  --
  device_name : VARCHAR(100)
  device_type : VARCHAR(50)
  status : VARCHAR(20)
  ip_address : VARCHAR(45)
  last_connected : TIMESTAMP
}}

entity "Sensor" as sensor {{
  * sensor_id : UUID <<PK>>
  * device_id : UUID <<FK>>
  --
  sensor_type : VARCHAR(50)
  unit : VARCHAR(20)
  min_value : FLOAT
  max_value : FLOAT
  current_value : FLOAT
  last_reading : TIMESTAMP
}}

entity "Automation_Rule" as rule {{
  * rule_id : UUID <<PK>>
  * project_id : VARCHAR(50) <<FK>>
  --
  rule_name : VARCHAR(100)
  trigger_condition : TEXT
  action : TEXT
  is_active : BOOLEAN
  created_at : TIMESTAMP
}}

entity "Event_Log" as log {{
  * log_id : BIGINT <<PK>>
  * project_id : VARCHAR(50) <<FK>>
  * device_id : UUID <<FK>>
  --
  event_type : VARCHAR(50)
  event_data : JSON
  severity : VARCHAR(20)
  timestamp : TIMESTAMP
}}

entity "Integration" as integration {{
  * integration_id : UUID <<PK>>
  * project_id : VARCHAR(50) <<FK>>
  --
  service_name : VARCHAR(100)
  protocol : VARCHAR(50)
  endpoint : VARCHAR(255)
  credentials : JSON
  is_active : BOOLEAN
}}

' Define relationships
user ||--o{{ project : "owns"
project ||--o{{ device : "contains"
project ||--o{{ rule : "defines"
project ||--o{{ log : "generates"
project ||--o{{ integration : "connects"
device ||--o{{ sensor : "has"
device ||--o{{ log : "produces"

note right of user
  User manages multiple
  smart home projects
end note

note right of project
  Each project represents
  a complete IoT solution
end note

note bottom of device
  Devices include:
  - Sensors
  - Actuators
  - Controllers
  - Gateways
end note

@enduml"""
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_er_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ ER Diagram generated: {output_path} ({size:,} bytes)")
        return True
    else:
        print(f"❌ ER Diagram generation failed")
        return False


def generate_flowchart_diagram(project_data):
    """Generate Flowchart Diagram"""
    print("\n🔷 Generating Flowchart Diagram...")
    
    title = project_data.get('name', 'Smart Home System')
    
    # Create flowchart from project workflow
    plantuml_code = f"""@startuml
!theme plain
title {title} - System Flowchart

start

:User Logs In;

if (Authentication Successful?) then (yes)
  :Load User Dashboard;
  :Display Projects;
  
  repeat
    :Select Action;
    
    if (Action Type?) then (View Devices)
      :Query Device Status;
      :Display Device List;
      :Show Sensor Readings;
      
    elseif (Control Device) then
      :Select Device;
      :Choose Action;
      :Send Control Command;
      
      if (Command Successful?) then (yes)
        :Update Device State;
        :Log Event;
        :Send Notification;
      else (no)
        :Display Error;
        :Log Failure;
      endif
      
    elseif (Configure Automation) then
      :Define Trigger;
      :Set Conditions;
      :Specify Actions;
      :Save Automation Rule;
      :Activate Rule;
      
    elseif (View Analytics) then
      :Query Historical Data;
      :Generate Charts;
      :Calculate Statistics;
      :Display Report;
      
    elseif (Manage Integrations) then
      :List Available Services;
      :Configure Connection;
      :Test Integration;
      
      if (Integration Works?) then (yes)
        :Enable Integration;
        :Start Data Sync;
      else (no)
        :Show Error Message;
      endif
      
    else (Settings)
      :Update Preferences;
      :Modify Notifications;
      :Configure Security;
    endif
    
  repeat while (Continue Using System?) is (yes)
  
  :User Logs Out;
  :Clear Session;
  
else (no)
  :Display Login Error;
  :Increment Failed Attempts;
  
  if (Max Attempts Reached?) then (yes)
    :Lock Account;
    :Send Security Alert;
  endif
endif

stop

note right
  Smart Home Automation Hub
  Main System Flowchart
  
  Handles:
  - User authentication
  - Device control
  - Automation rules
  - Analytics
  - Integrations
end note

@enduml"""
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_flowchart_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ Flowchart Diagram generated: {output_path} ({size:,} bytes)")
        return True
    else:
        print(f"❌ Flowchart Diagram generation failed")
        return False


def generate_workflow_diagram(project_data):
    """Generate Workflow Diagram (from dataset)"""
    print("\n🔷 Generating Workflow Diagram...")
    
    # Use the workflow diagram from the dataset
    plantuml_code = project_data['diagrams']['workflow']
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_workflow_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ Workflow Diagram generated: {output_path} ({size:,} bytes)")
        return True
    else:
        print(f"❌ Workflow Diagram generation failed")
        return False


def main():
    """Main execution function"""
    print("=" * 80)
    print("COMPREHENSIVE DIAGRAM GENERATION - ALL 6 TYPES")
    print("Project: Smart Home Automation Hub (iot-smart_home-001)")
    print("=" * 80)
    
    # Load project data
    print("\n📂 Loading project data from dataset...")
    project_data = load_project_from_dataset()
    print(f"✅ Loaded: {project_data['name']}")
    print(f"   Category: {project_data['category']} / {project_data['subcategory']}")
    print(f"   Difficulty: {project_data['difficulty']}")
    print(f"   Estimated Time: {project_data['estimatedTime']}")
    
    # Ensure diagrams directory exists
    diagrams_dir = Path(__file__).parent.parent / "diagrams"
    diagrams_dir.mkdir(exist_ok=True)
    
    print("\n" + "=" * 80)
    print("GENERATING ALL DIAGRAMS")
    print("=" * 80)
    
    # Generate all diagrams
    results = []
    
    results.append(("Class Diagram", generate_class_diagram(project_data)))
    results.append(("Sequence Diagram", generate_sequence_diagram(project_data)))
    results.append(("Use Case Diagram", generate_usecase_diagram(project_data)))
    results.append(("ER Diagram", generate_er_diagram(project_data)))
    results.append(("Flowchart Diagram", generate_flowchart_diagram(project_data)))
    results.append(("Workflow Diagram", generate_workflow_diagram(project_data)))
    
    # Summary
    print("\n" + "=" * 80)
    print("GENERATION SUMMARY")
    print("=" * 80)
    
    success_count = sum(1 for _, success in results if success)
    total_count = len(results)
    
    for diagram_type, success in results:
        status = "✅ SUCCESS" if success else "❌ FAILED"
        print(f"{status} - {diagram_type}")
    
    print("\n" + "-" * 80)
    print(f"Total: {success_count}/{total_count} diagrams generated successfully")
    print(f"Success Rate: {(success_count/total_count)*100:.1f}%")
    
    # List all generated files
    print("\n" + "=" * 80)
    print("GENERATED FILES")
    print("=" * 80)
    
    diagrams_dir = Path(__file__).parent.parent / "diagrams"
    total_size = 0
    
    for png_file in sorted(diagrams_dir.glob("smart_home_*.png")):
        size = os.path.getsize(png_file)
        total_size += size
        print(f"📄 {png_file.name:40s} - {size:>10,} bytes")
    
    print("-" * 80)
    print(f"Total Size: {total_size:,} bytes ({total_size/1024:.2f} KB)")
    
    print("\n" + "=" * 80)
    print("✅ DIAGRAM GENERATION COMPLETE!")
    print("=" * 80)


if __name__ == "__main__":
    main()
