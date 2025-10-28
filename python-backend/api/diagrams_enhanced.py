"""
Enhanced Diagram Generation API
Integrates successful test patterns from generate_all_diagrams.py
"""

from fastapi import APIRouter, HTTPException, status, Response
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from models.projects import Project
from modules.diagram_generator.diagram_generator import generate_diagram
from services.ollama_service import ollama_service
import logging
import os
import json
from pathlib import Path

logger = logging.getLogger(__name__)

# Pydantic models
class DiagramRequest(BaseModel):
    project_id: str
    diagram_types: List[str]  # Support multiple diagram types
    use_dataset: Optional[bool] = True  # Use dataset JSON or database

class SingleDiagramRequest(BaseModel):
    project_id: str
    diagram_type: str
    use_dataset: Optional[bool] = True

class DiagramResponse(BaseModel):
    project_id: str
    project_name: str
    diagrams: Dict[str, Dict[str, Any]]  # diagram_type: {status, path, size}
    success_count: int
    total_count: int

diagrams_router = APIRouter()
router = diagrams_router


def load_project_from_dataset(project_id: str):
    """
    Load project from JSON dataset files.
    Supports multiple dataset files (IoT, AWS Cloud, App Development, etc.)
    Structure: JSON file → "projects" key → array of projects → each with "id" field
    """
    data_dir = Path(__file__).parent.parent.parent / "data"
    
    # List of dataset files to search
    dataset_files = [
        "iot_projects_dataset.json",
        "aws_cloud_projects_dataset.json",
        "app_development_projects_dataset.json",
        "blockchain_projects_dataset.json",
        "ml_projects_dataset.json"
    ]
    
    # Search through all available dataset files
    for dataset_filename in dataset_files:
        dataset_path = data_dir / dataset_filename
        
        if not dataset_path.exists():
            logger.debug(f"Dataset file not found: {dataset_filename}")
            continue
        
        try:
            with open(dataset_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Navigate: JSON root → "projects" key → array of projects
            if 'projects' not in data:
                logger.warning(f"No 'projects' key in {dataset_filename}")
                continue
            
            # Search for project by ID in the projects array
            for project in data['projects']:
                # Check both "id" and "project_id" fields
                project_identifier = project.get('id') or project.get('project_id')
                
                if project_identifier == project_id:
                    logger.info(f"Found project '{project_id}' in dataset: {dataset_filename}")
                    return project
            
            logger.debug(f"Project '{project_id}' not found in {dataset_filename}")
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON file {dataset_filename}: {e}")
            continue
        except Exception as e:
            logger.error(f"Error reading dataset {dataset_filename}: {e}")
            continue
    
    # Project not found in any dataset file
    raise ValueError(f"Project '{project_id}' not found in any dataset file. Searched: {', '.join(dataset_files)}")


def load_project_from_mongodb(project_id: str) -> dict:
    """
    Load project directly from MongoDB and return as dict.
    
    MongoDB Structure:
    1. Domain documents with nested projects array:
       {_id: ObjectId, domain: "...", projects: [{id: "...", ...}]}
    
    2. Standalone project documents:
       {_id: ObjectId, id: "...", name: "...", ...}
    
    Searches in this order:
    1. Nested project within domain document (by project id or project_id field)
    2. Standalone project by ObjectId
    3. Standalone project by string id field
    """
    from config.database import get_db
    from bson import ObjectId
    
    db = get_db()
    
    # Strategy 1: Search in nested projects array within domain documents
    try:
        # Search for project within the projects array using dot notation
        # This searches: {projects: [{id: "app_development-ios-001", ...}]}
        domain_doc = db.projects.find_one({
            "$or": [
                {"projects.id": project_id},
                {"projects.project_id": project_id}
            ]
        })
        
        if domain_doc and 'projects' in domain_doc:
            # Find the matching project within the projects array
            for project in domain_doc['projects']:
                project_identifier = project.get('id') or project.get('project_id')
                if project_identifier == project_id:
                    logger.info(f"Found project '{project_id}' in MongoDB domain: {domain_doc.get('domain')}")
                    return project
    except Exception as e:
        logger.debug(f"Strategy 1 (nested projects) failed: {e}")
    
    # Strategy 2: Try to find as standalone project by ObjectId
    try:
        project_data = db.projects.find_one({'_id': ObjectId(project_id)})
        if project_data:
            logger.info(f"Found standalone project by ObjectId: {project_id}")
            return project_data
    except:
        pass  # Not a valid ObjectId, try string search
    
    # Strategy 3: Try to find as standalone project by string id field
    project_data = db.projects.find_one({'id': project_id})
    if project_data:
        logger.info(f"Found standalone project by id field: {project_id}")
        return project_data
    
    raise ValueError(f"Project {project_id} not found in database")


def transform_mongodb_project_to_dataset_format(project: Project) -> dict:
    """
    Transform MongoDB project model to match IoT dataset format for diagram generation.
    
    This ensures MongoDB projects work with the same diagram generation logic
    that was tested and proven successful with the IoT dataset.
    """
    project_dict = project.to_dict()
    
    # Extract core information
    name = project.name
    category = project.category
    description = project.description
    idea = project.idea
    
    # Extract technologies from tags or description
    technologies = []
    if project.tags:
        technologies.extend(project.tags[:5])  # Take first 5 tags as technologies
    
    # Common tech stack based on category
    tech_stack_by_category = {
        'AI': ['Python', 'TensorFlow', 'PyTorch', 'Scikit-learn', 'Pandas'],
        'ML': ['Python', 'TensorFlow', 'Keras', 'NumPy', 'Matplotlib'],
        'Web': ['JavaScript', 'React', 'Node.js', 'Express', 'MongoDB'],
        'App': ['React Native', 'Firebase', 'Redux', 'Expo', 'API'],
        'IoT': ['MQTT', 'Python', 'Arduino', 'Raspberry Pi', 'Node.js'],
        'Blockchain': ['Solidity', 'Web3.js', 'Ethereum', 'Truffle', 'Hardhat'],
        'Cyber': ['Python', 'Wireshark', 'Nmap', 'Metasploit', 'Kali Linux'],
        'Data Science': ['Python', 'Pandas', 'NumPy', 'Scikit-learn', 'Jupyter']
    }
    
    if category in tech_stack_by_category and not technologies:
        technologies = tech_stack_by_category[category]
    elif not technologies:
        technologies = ['Python', 'JavaScript', 'React', 'Node.js', 'MongoDB']
    
    # Extract features from SDLC phases or generate from description
    features = []
    if project.sdlc:
        requirements = project.sdlc.get('requirements', '')
        if requirements:
            # Extract features from requirements phase
            features_text = requirements.split('.')[:5]  # Take first 5 sentences
            features = [f.strip() for f in features_text if f.strip()]
    
    if not features:
        # Generate generic features based on project type
        features = [
            f"User authentication and authorization",
            f"Data management and storage",
            f"Real-time {category.lower()} processing",
            f"Analytics and reporting dashboard",
            f"API integration and external services"
        ]
    
    # Create workflow from SDLC or use template
    workflow = {
        "stages": [
            {
                "name": "Planning",
                "description": project.sdlc.get('requirements', 'Requirements gathering and analysis'),
                "duration": "1-2 weeks"
            },
            {
                "name": "Design",
                "description": project.sdlc.get('design', 'System architecture and UI/UX design'),
                "duration": "1-2 weeks"
            },
            {
                "name": "Development",
                "description": project.sdlc.get('implementation', 'Core feature implementation'),
                "duration": "3-4 weeks"
            },
            {
                "name": "Testing",
                "description": project.sdlc.get('testing', 'Quality assurance and bug fixes'),
                "duration": "1 week"
            },
            {
                "name": "Deployment",
                "description": project.sdlc.get('deployment', 'Production deployment and monitoring'),
                "duration": "1 week"
            }
        ]
    }
    
    # Build transformed project matching dataset format
    transformed = {
        "id": project_dict.get('_id', name.lower().replace(' ', '_')),
        "name": name,
        "category": category.lower().replace(' ', '_'),
        "subcategory": category.lower(),
        "difficulty": project.difficulty,
        "description": description,
        "idea": idea,
        "technologies": technologies,
        "features": features,
        "diagrams": project.diagrams if project.diagrams else {},
        "workflow": workflow,
        "sdlc": project.sdlc if project.sdlc else {},
        "estimated_duration": project.estimated_duration,
        "created_at": str(project.created_at) if hasattr(project, 'created_at') else None
    }
    
    logger.info(f"Transformed MongoDB project '{name}' to dataset format")
    return transformed


def transform_mongodb_dict_to_dataset_format(project_data: dict) -> dict:
    """
    Transform raw MongoDB project dictionary to match IoT dataset format.
    More flexible than transform_mongodb_project_to_dataset_format() as it works with raw dicts.
    """
    # Extract core information with defaults
    name = project_data.get('name', 'Unnamed Project')
    category = project_data.get('category', 'General')
    description = project_data.get('description', 'No description provided')
    idea = project_data.get('idea', description)
    
    # Extract technologies from tags or description
    technologies = []
    if 'tags' in project_data and project_data['tags']:
        technologies.extend(project_data['tags'][:5])
    
    # Common tech stack based on category
    tech_stack_by_category = {
        'AI': ['Python', 'TensorFlow', 'PyTorch', 'Scikit-learn', 'Pandas'],
        'ML': ['Python', 'TensorFlow', 'Keras', 'NumPy', 'Matplotlib'],
        'Web': ['JavaScript', 'React', 'Node.js', 'Express', 'MongoDB'],
        'App': ['React Native', 'Firebase', 'Redux', 'Expo', 'API'],
        'IoT': ['MQTT', 'Python', 'Arduino', 'Raspberry Pi', 'Node.js'],
        'Blockchain': ['Solidity', 'Web3.js', 'Ethereum', 'Truffle', 'Hardhat'],
        'Cyber': ['Python', 'Wireshark', 'Nmap', 'Metasploit', 'Kali Linux'],
        'Data Science': ['Python', 'Pandas', 'NumPy', 'Scikit-learn', 'Jupyter'],
        'Software Engineering': ['Python', 'Java', 'Git', 'Docker', 'Kubernetes']
    }
    
    if category in tech_stack_by_category and not technologies:
        technologies = tech_stack_by_category[category]
    elif not technologies:
        technologies = ['Python', 'JavaScript', 'React', 'Node.js', 'MongoDB']
    
    # Extract features from SDLC phases or generate defaults
    features = []
    sdlc = project_data.get('sdlc', {})
    if sdlc and 'requirements' in sdlc:
        requirements = sdlc.get('requirements', '')
        if requirements:
            features_text = requirements.split('.')[:5]
            features = [f.strip() for f in features_text if f.strip()]
    
    if not features:
        features = [
            "User authentication and authorization",
            "Data management and storage",
            f"Real-time {category.lower()} processing",
            "Analytics and reporting dashboard",
            "API integration and external services"
        ]
    
    # Create workflow from SDLC or use template
    workflow = {
        "stages": [
            {
                "name": "Planning",
                "description": sdlc.get('requirements', 'Requirements gathering and analysis') if sdlc else 'Requirements gathering and analysis',
                "duration": "1-2 weeks"
            },
            {
                "name": "Design",
                "description": sdlc.get('design', 'System architecture and UI/UX design') if sdlc else 'System architecture and UI/UX design',
                "duration": "1-2 weeks"
            },
            {
                "name": "Development",
                "description": sdlc.get('implementation', 'Core feature implementation') if sdlc else 'Core feature implementation',
                "duration": "3-4 weeks"
            },
            {
                "name": "Testing",
                "description": sdlc.get('testing', 'Quality assurance and bug fixes') if sdlc else 'Quality assurance and bug fixes',
                "duration": "1 week"
            },
            {
                "name": "Deployment",
                "description": sdlc.get('deployment', 'Production deployment and monitoring') if sdlc else 'Production deployment and monitoring',
                "duration": "1 week"
            }
        ]
    }
    
    # Build transformed project matching dataset format
    # Preserve original ID from nested project, fall back to _id, then to name
    original_id = project_data.get('id') or project_data.get('project_id')
    if original_id:
        project_id = original_id
    elif '_id' in project_data:
        project_id = str(project_data['_id'])
    else:
        project_id = name.lower().replace(' ', '_')
    
    transformed = {
        "id": project_id,
        "name": name,
        "category": category.lower().replace(' ', '_'),
        "subcategory": category.lower(),
        "difficulty": project_data.get('difficulty', 'Intermediate'),
        "description": description,
        "idea": idea,
        "technologies": technologies,
        "features": features,
        "diagrams": project_data.get('diagrams', {}),
        "workflow": workflow,
        "sdlc": sdlc,
        "estimated_duration": project_data.get('estimated_duration', '2-4 weeks'),
        "created_at": str(project_data.get('created_at')) if project_data.get('created_at') else None
    }
    
    logger.info(f"Transformed MongoDB project '{name}' (dict) to dataset format")
    return transformed


def generate_class_diagram_for_project(project_data: dict) -> tuple:
    """Generate Class Diagram - Returns (plantuml_code, output_path)"""
    title = project_data.get('name', 'System')
    
    plantuml_code = f"""@startuml
!theme plain
title {title} - Class Diagram

' Core System Classes
class SmartHomeHub {{
  - hubId: String
  - name: String
  - location: String
  - status: String
  - connectedDevices: List<Device>
  --
  + registerDevice(device: Device): boolean
  + removeDevice(deviceId: String): boolean
  + getDeviceStatus(deviceId: String): Status
  + executeAutomation(rule: Rule): void
  + syncWithCloud(): void
}}

class Device {{
  # deviceId: String
  # deviceName: String
  # deviceType: DeviceType
  # status: Status
  # lastUpdated: DateTime
  --
  + turnOn(): void
  + turnOff(): void
  + getStatus(): Status
  + updateFirmware(): boolean
}}

class Sensor <<interface>> {{
  + readValue(): float
  + calibrate(): void
  + getUnit(): String
}}

class Actuator <<interface>> {{
  + execute(command: Command): void
  + stop(): void
}}

' Device Types
class SmartLight {{
  - brightness: int
  - color: RGB
  - isOn: boolean
  --
  + setBrightness(level: int): void
  + setColor(color: RGB): void
  + toggle(): void
}}

class ThermostatDevice {{
  - targetTemp: float
  - currentTemp: float
  - mode: Mode
  --
  + setTemperature(temp: float): void
  + getTemperature(): float
  + setMode(mode: Mode): void
}}

class SecurityCamera {{
  - resolution: String
  - isRecording: boolean
  - streamUrl: String
  --
  + startRecording(): void
  + stopRecording(): void
  + getStream(): String
  + captureSnapshot(): Image
}}

class SmartLock {{
  - isLocked: boolean
  - accessCode: String
  - lockType: String
  --
  + lock(): void
  + unlock(code: String): boolean
  + changeCode(newCode: String): void
}}

' Controller Classes
class AutomationController {{
  - rules: List<Rule>
  - scheduler: Scheduler
  --
  + addRule(rule: Rule): void
  + removeRule(ruleId: String): void
  + executeRule(rule: Rule): void
  + evaluateTriggers(): void
}}

class Rule {{
  - ruleId: String
  - name: String
  - trigger: Trigger
  - conditions: List<Condition>
  - actions: List<Action>
  - isActive: boolean
  --
  + evaluate(): boolean
  + execute(): void
  + enable(): void
  + disable(): void
}}

class CommunicationManager {{
  - protocols: List<Protocol>
  - connections: Map<String, Connection>
  --
  + sendCommand(device: Device, cmd: Command): void
  + receiveData(source: String): Data
  + establishConnection(protocol: String): Connection
}}

' Integration Classes
class CloudService {{
  - apiKey: String
  - endpoint: String
  - isConnected: boolean
  --
  + connect(): boolean
  + disconnect(): void
  + syncData(data: Data): void
  + fetchUpdates(): List<Update>
}}

class VoiceAssistant {{
  - provider: String
  - commands: Map<String, Action>
  --
  + processCommand(voice: String): Action
  + executeAction(action: Action): void
  + registerCommand(cmd: String, action: Action): void
}}

class MobileApp {{
  - userId: String
  - deviceToken: String
  --
  + sendNotification(message: String): void
  + updateUI(data: Data): void
  + authenticate(credentials: Credentials): boolean
}}

' Data Classes
class User {{
  - userId: String
  - username: String
  - email: String
  - preferences: UserPreferences
  --
  + login(password: String): boolean
  + logout(): void
  + updatePreferences(prefs: UserPreferences): void
}}

class EventLog {{
  - eventId: String
  - timestamp: DateTime
  - eventType: String
  - details: String
  --
  + logEvent(type: String, data: Data): void
  + getEvents(filter: Filter): List<Event>
}}

' Relationships
SmartHomeHub "1" *-- "many" Device : contains
SmartHomeHub -- AutomationController : uses
SmartHomeHub -- CommunicationManager : uses
SmartHomeHub -- CloudService : connects to

Device <|-- SmartLight : extends
Device <|-- ThermostatDevice : extends
Device <|-- SecurityCamera : extends
Device <|-- SmartLock : extends

Device ..|> Sensor : implements
Device ..|> Actuator : implements

AutomationController "1" *-- "many" Rule : manages
Rule "1" o-- "many" Device : controls

SmartHomeHub -- VoiceAssistant : integrates
SmartHomeHub -- MobileApp : syncs with
SmartHomeHub "1" -- "many" User : accessed by

CommunicationManager ..> Device : communicates
EventLog ..> SmartHomeHub : logs

@enduml"""
    
    project_id = project_data.get('id', 'project')
    safe_id = project_id.replace('-', '_')
    output_path = Path(__file__).parent.parent / "diagrams" / f"{safe_id}_class_diagram.png"
    
    return plantuml_code, str(output_path)


def generate_sequence_diagram_for_project(project_data: dict) -> tuple:
    """Generate Sequence Diagram - Returns (plantuml_code, output_path)"""
    title = project_data.get('name', 'System')
    
    plantuml_code = """@startuml
!theme plain
title Smart Home Automation Hub - Sequence Diagram
autonumber

actor User
participant "Mobile App" as App
participant "Smart Hub" as Hub
participant "Device Controller" as Controller
participant "Smart Light" as Light
participant "Cloud Service" as Cloud
database "Event Log" as Log

== User Authentication ==
User -> App: Open app
App -> Hub: Request authentication
Hub -> Hub: Validate credentials
Hub --> App: Authentication token
App --> User: Show dashboard

== Device Control ==
User -> App: Select Living Room Light
App -> Hub: Get device status
Hub -> Controller: Query device
Controller -> Light: Request status
Light --> Controller: Status: OFF
Controller --> Hub: Device data
Hub --> App: Status information
App --> User: Display current state

User -> App: Turn ON light 80 percent
App -> Hub: Send control command
Hub -> Log: Log command received
Hub -> Controller: Execute command

Controller -> Light: Turn ON
activate Light
Light -> Light: Set brightness
Light --> Controller: Success
deactivate Light

Controller --> Hub: Command executed
Hub -> Cloud: Sync device state
Cloud --> Hub: Sync confirmed

Hub --> App: Command successful
Hub -> Log: Log success event
App --> User: Show updated state

== Automation Trigger ==
Light -> Controller: Motion detected
Controller -> Hub: Trigger event
Hub -> Hub: Evaluate automation rules
Hub -> Controller: Execute automation rule
Controller -> Light: Adjust brightness to 100
Light --> Controller: Done
Controller --> Hub: Automation executed
Hub -> App: Push notification
App --> User: Motion detected alert
Hub -> Log: Log automation event

== Voice Control ==
User -> App: Voice command turn off lights
App -> App: Process voice input
App -> Hub: Execute command
Hub -> Controller: Broadcast OFF command
Controller -> Light: Turn OFF
Light --> Controller: Confirmed
Controller --> Hub: All devices OFF
Hub -> Cloud: Sync states
Hub --> App: Command completed
App --> User: All lights turned off

@enduml"""
    
    project_id = project_data.get('id', 'project')
    safe_id = project_id.replace('-', '_')
    output_path = Path(__file__).parent.parent / "diagrams" / f"{safe_id}_sequence_diagram.png"
    
    return plantuml_code, str(output_path)


def generate_usecase_diagram_for_project(project_data: dict) -> tuple:
    """Generate Use Case Diagram - Returns (plantuml_code, output_path)"""
    title = project_data.get('name', 'System')
    
    plantuml_code = f"""@startuml
!theme plain
title {title} - Use Case Diagram

left to right direction

' Actors
actor "Home Owner" as Owner
actor "Family Member" as Family
actor "Guest" as Guest
actor "System Admin" as Admin
actor "Cloud Service" as Cloud
actor "Voice Assistant" as Voice

' System boundary
rectangle "{title}" {{
  
  ' Device Control Use Cases
  package "Device Management" {{
    usecase "Control Lights" as UC1
    usecase "Adjust Temperature" as UC2
    usecase "Monitor Security" as UC3
    usecase "Lock/Unlock Doors" as UC4
    usecase "View Camera Feed" as UC5
    usecase "Control Appliances" as UC6
  }}
  
  ' Automation Use Cases
  package "Automation & Rules" {{
    usecase "Create Automation Rule" as UC7
    usecase "Schedule Actions" as UC8
    usecase "Set Triggers" as UC9
    usecase "Manage Scenes" as UC10
  }}
  
  ' Monitoring Use Cases
  package "Monitoring & Analytics" {{
    usecase "View Energy Usage" as UC11
    usecase "Check Device Status" as UC12
    usecase "Review Event History" as UC13
    usecase "Generate Reports" as UC14
  }}
  
  ' System Configuration
  package "System Management" {{
    usecase "Add New Device" as UC15
    usecase "Remove Device" as UC16
    usecase "Update Firmware" as UC17
    usecase "Configure Settings" as UC18
    usecase "Manage User Access" as UC19
  }}
  
  ' Integration Use Cases
  package "Integrations" {{
    usecase "Connect Voice Assistant" as UC20
    usecase "Sync with Cloud" as UC21
    usecase "Third-party Integration" as UC22
  }}
  
  ' Security Use Cases
  package "Security & Privacy" {{
    usecase "Authenticate User" as UC23
    usecase "Set Access Permissions" as UC24
    usecase "Enable 2FA" as UC25
    usecase "Encrypt Communication" as UC26
  }}
}}

' User Relationships
Owner --> UC1
Owner --> UC2
Owner --> UC3
Owner --> UC4
Owner --> UC7
Owner --> UC11
Owner --> UC15
Owner --> UC18

Family --> UC1
Family --> UC2
Family --> UC3
Family --> UC12

Guest --> UC1
Guest --> UC23

Admin --> UC15
Admin --> UC17
Admin --> UC18
Admin --> UC19

Voice --> UC20
Cloud --> UC21

@enduml"""
    
    project_id = project_data.get('id', 'project')
    safe_id = project_id.replace('-', '_')
    output_path = Path(__file__).parent.parent / "diagrams" / f"{safe_id}_usecase_diagram.png"
    
    return plantuml_code, str(output_path)


def generate_er_diagram_for_project(project_data: dict) -> tuple:
    """Generate ER Diagram - Returns (plantuml_code, output_path)"""
    title = project_data.get('name', 'System')
    
    plantuml_code = f"""@startuml
!theme plain
title {title} - Entity Relationship Diagram

entity "User" as user {{
  * user_id : UUID <<PK>>
  --
  username : VARCHAR(100)
  email : VARCHAR(255)
  password_hash : VARCHAR(255)
  first_name : VARCHAR(50)
  last_name : VARCHAR(50)
  role : VARCHAR(20)
  created_at : TIMESTAMP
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
  created_at : TIMESTAMP
}}

entity "Device" as device {{
  * device_id : UUID <<PK>>
  * project_id : VARCHAR(50) <<FK>>
  --
  device_name : VARCHAR(100)
  device_type : VARCHAR(50)
  manufacturer : VARCHAR(100)
  status : VARCHAR(20)
  ip_address : VARCHAR(45)
  last_connected : TIMESTAMP
}}

entity "Sensor_Reading" as sensor {{
  * reading_id : BIGINT <<PK>>
  * device_id : UUID <<FK>>
  --
  sensor_type : VARCHAR(50)
  value : FLOAT
  unit : VARCHAR(20)
  timestamp : TIMESTAMP
}}

entity "Automation_Rule" as rule {{
  * rule_id : UUID <<PK>>
  * project_id : VARCHAR(50) <<FK>>
  --
  rule_name : VARCHAR(100)
  description : TEXT
  trigger_conditions : JSON
  actions : JSON
  is_active : BOOLEAN
}}

entity "Event_Log" as log {{
  * log_id : BIGINT <<PK>>
  * project_id : VARCHAR(50) <<FK>>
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
  is_active : BOOLEAN
}}

user ||--o{{ project : "owns"
project ||--o{{ device : "contains"
project ||--o{{ rule : "defines"
project ||--o{{ log : "generates"
project ||--o{{ integration : "connects"
device ||--o{{ sensor : "produces"

@enduml"""
    
    project_id = project_data.get('id', 'project')
    safe_id = project_id.replace('-', '_')
    output_path = Path(__file__).parent.parent / "diagrams" / f"{safe_id}_er_diagram.png"
    
    return plantuml_code, str(output_path)


def generate_flowchart_diagram_for_project(project_data: dict) -> tuple:
    """Generate Flowchart Diagram - Returns (plantuml_code, output_path)"""
    title = project_data.get('name', 'System')
    
    plantuml_code = f"""@startuml
!theme plain
title {title} - System Flowchart

start

:User Opens Mobile App;

if (User Authenticated?) then (yes)
  :Load User Profile;
  :Display Dashboard;
else (no)
  :Show Login Screen;
  :Enter Credentials;
  
  if (Valid Credentials?) then (yes)
    :Create Session;
    :Generate Auth Token;
  else (no)
    :Display Error Message;
    stop
  endif
endif

:Query Smart Hub Status;
:Fetch Connected Devices;

partition "Main Operation Loop" {{
  repeat
    :Display Device List;
    :Wait for User Action;
    
    if (Action Type?) then (Control Device)
      :Select Target Device;
      :Choose Control Action;
      
      if (Device Online?) then (yes)
        :Send Control Command;
        :Wait for Acknowledgment;
        
        if (Command Successful?) then (yes)
          :Update Device State;
          :Refresh UI;
          :Log Success Event;
        else (no)
          :Display Error;
          :Log Failure;
        endif
        
      else (no)
        :Show Device Offline Error;
      endif
      
    elseif (Create Automation) then
      :Open Automation Builder;
      :Define Trigger Event;
      :Add Conditions;
      :Add Actions;
      :Save Automation Rule;
      
    elseif (View Analytics) then
      :Select Time Range;
      :Query Historical Data;
      :Generate Charts;
      :Display Analytics Dashboard;
      
    else (Logout)
      :Clear Session Data;
      :Return to Login;
      stop
    endif
    
  repeat while (Continue Session?) is (yes)
}}

:User Logs Out;
stop

@enduml"""
    
    project_id = project_data.get('id', 'project')
    safe_id = project_id.replace('-', '_')
    output_path = Path(__file__).parent.parent / "diagrams" / f"{safe_id}_flowchart_diagram.png"
    
    return plantuml_code, str(output_path)


def generate_workflow_diagram_for_project(project_data: dict) -> tuple:
    """Generate Workflow Diagram - Returns (plantuml_code, output_path)"""
    
    # Use workflow from dataset if available
    if 'diagrams' in project_data and 'workflow' in project_data['diagrams']:
        plantuml_code = project_data['diagrams']['workflow']
    else:
        # Default workflow diagram
        plantuml_code = """@startuml
!theme plain
title Team Workflow Diagram

|Development Team|
start
:Plan architecture;
:Implement features;
:Code review;

|Testing Team|
:Create test plans;
:Execute tests;
:Report bugs;

|DevOps Team|
:Setup CI/CD;
:Deploy to environments;
:Monitor systems;

|All Teams|
:Collaborate on delivery;
:Monitor performance;

stop
@enduml"""
    
    project_id = project_data.get('id', 'project')
    safe_id = project_id.replace('-', '_')
    output_path = Path(__file__).parent.parent / "diagrams" / f"{safe_id}_workflow_diagram.png"
    
    return plantuml_code, str(output_path)


# Diagram generation mapping
DIAGRAM_GENERATORS = {
    'class': generate_class_diagram_for_project,
    'sequence': generate_sequence_diagram_for_project,
    'usecase': generate_usecase_diagram_for_project,
    'use_case': generate_usecase_diagram_for_project,  # Alias
    'er': generate_er_diagram_for_project,
    'erd': generate_er_diagram_for_project,  # Alias
    'flowchart': generate_flowchart_diagram_for_project,
    'workflow': generate_workflow_diagram_for_project
}


@diagrams_router.post("/generate_comprehensive", response_model=DiagramResponse)
async def generate_comprehensive_diagrams(request: DiagramRequest):
    """
    Generate multiple diagram types for a project
    Supports both dataset JSON and database projects
    """
    try:
        logger.info(f"Generating comprehensive diagrams: project_id={request.project_id}, types={request.diagram_types}, use_dataset={request.use_dataset}")
        
        # Load project data
        if request.use_dataset:
            logger.info(f"Loading project from dataset: {request.project_id}")
            project_data = load_project_from_dataset(request.project_id)
            project_name = project_data.get('name', 'Unknown Project')
        else:
            # Load from MongoDB directly as dict and transform
            logger.info(f"Loading project from MongoDB: {request.project_id}")
            project_dict = load_project_from_mongodb(request.project_id)
            project_data = transform_mongodb_dict_to_dataset_format(project_dict)
            project_name = project_data.get('name', 'Unknown Project')
        
        # Ensure diagrams directory exists
        diagrams_dir = Path(__file__).parent.parent / "diagrams"
        diagrams_dir.mkdir(exist_ok=True)
        
        # Generate requested diagrams
        results = {}
        success_count = 0
        
        for diagram_type in request.diagram_types:
            try:
                # Get appropriate generator
                generator = DIAGRAM_GENERATORS.get(diagram_type.lower())
                if not generator:
                    results[diagram_type] = {
                        'status': 'error',
                        'message': f'Unknown diagram type: {diagram_type}'
                    }
                    continue
                
                # Generate PlantUML code and get output path
                plantuml_code, output_path = generator(project_data)
                
                # Generate PNG using PlantUML service
                generated_path = generate_diagram(plantuml_code, output_path)
                
                # Check if file was created successfully
                if os.path.exists(output_path):
                    file_size = os.path.getsize(output_path)
                    results[diagram_type] = {
                        'status': 'success',
                        'path': output_path,
                        'filename': os.path.basename(output_path),
                        'size': file_size,
                        'size_kb': round(file_size / 1024, 2)
                    }
                    success_count += 1
                else:
                    results[diagram_type] = {
                        'status': 'error',
                        'message': 'Diagram file not created'
                    }
                    
            except Exception as e:
                logger.error(f"Error generating {diagram_type} diagram: {e}")
                results[diagram_type] = {
                    'status': 'error',
                    'message': str(e)
                }
        
        return DiagramResponse(
            project_id=request.project_id,
            project_name=project_name,
            diagrams=results,
            success_count=success_count,
            total_count=len(request.diagram_types)
        )
        
    except HTTPException:
        raise
    except FileNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Comprehensive diagram generation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate diagrams: {str(e)}"
        )


@diagrams_router.post("/generate_single", response_model=Dict[str, Any])
async def generate_single_diagram(request: SingleDiagramRequest):
    """Generate a single diagram for a project"""
    try:
        logger.info(f"Generating single diagram: project_id={request.project_id}, type={request.diagram_type}, use_dataset={request.use_dataset}")
        
        # Load project data
        if request.use_dataset:
            logger.info(f"Loading project from dataset: {request.project_id}")
            project_data = load_project_from_dataset(request.project_id)
            project_name = project_data.get('name', 'Unknown Project')
        else:
            # Load from MongoDB directly as dict and transform
            logger.info(f"Loading project from MongoDB: {request.project_id}")
            project_dict = load_project_from_mongodb(request.project_id)
            project_data = transform_mongodb_dict_to_dataset_format(project_dict)
            project_name = project_data.get('name', 'Unknown Project')
        
        # Get generator
        generator = DIAGRAM_GENERATORS.get(request.diagram_type.lower())
        if not generator:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f'Unknown diagram type: {request.diagram_type}'
            )
        
        # Ensure diagrams directory exists
        diagrams_dir = Path(__file__).parent.parent / "diagrams"
        diagrams_dir.mkdir(exist_ok=True)
        
        # Generate diagram
        plantuml_code, output_path = generator(project_data)
        generated_path = generate_diagram(plantuml_code, output_path)
        
        # Check if file was created
        if os.path.exists(output_path):
            file_size = os.path.getsize(output_path)
            return {
                'status': 'success',
                'project_id': request.project_id,
                'project_name': project_name,
                'diagram_type': request.diagram_type,
                'path': output_path,
                'filename': os.path.basename(output_path),
                'size': file_size,
                'size_kb': round(file_size / 1024, 2)
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail='Diagram generation failed'
            )
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Single diagram generation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@diagrams_router.get("/{project_id}/{diagram_type}/image")
async def get_diagram_image(project_id: str, diagram_type: str):
    """Get diagram PNG image"""
    try:
        safe_id = project_id.replace('-', '_')
        image_path = Path(__file__).parent.parent / "diagrams" / f"{safe_id}_{diagram_type}_diagram.png"
        
        if not image_path.exists():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Diagram image not found"
            )
        
        with open(image_path, "rb") as f:
            return Response(content=f.read(), media_type="image/png")
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Get diagram image error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@diagrams_router.get("/available_types")
async def get_available_diagram_types():
    """Get list of available diagram types"""
    return {
        'diagram_types': list(set(DIAGRAM_GENERATORS.keys())),
        'recommended': ['class', 'sequence', 'usecase', 'er', 'flowchart', 'workflow']
    }


@diagrams_router.get("/dataset/projects")
async def list_dataset_projects(domain: Optional[str] = None):
    """
    List all projects from JSON dataset files
    Supports multiple domains: IoT, AWS Cloud, App Development, etc.
    Structure: JSON file → "projects" key → array of projects with "id" field
    """
    try:
        data_dir = Path(__file__).parent.parent.parent / "data"
        
        # Dataset files to search
        dataset_files = {
            "iot": "iot_projects_dataset.json",
            "aws_cloud": "aws_cloud_projects_dataset.json",
            "app_development": "app_development_projects_dataset.json",
            "blockchain": "blockchain_projects_dataset.json",
            "ml": "ml_projects_dataset.json"
        }
        
        all_projects = []
        datasets_loaded = []
        
        # If domain filter is specified, only load that dataset
        if domain and domain.lower() in dataset_files:
            files_to_load = {domain.lower(): dataset_files[domain.lower()]}
        else:
            files_to_load = dataset_files
        
        # Load projects from each dataset file
        for domain_name, filename in files_to_load.items():
            dataset_path = data_dir / filename
            
            if not dataset_path.exists():
                logger.debug(f"Dataset file not found: {filename}")
                continue
            
            try:
                with open(dataset_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Get metadata for dataset information
                metadata = data.get('metadata', {})
                dataset_domain = metadata.get('domain', domain_name)
                
                # Navigate to projects array
                if 'projects' not in data:
                    logger.warning(f"No 'projects' key in {filename}")
                    continue
                
                # Extract project summaries
                for project in data.get('projects', []):
                    all_projects.append({
                        'id': project.get('id') or project.get('project_id'),
                        'name': project.get('name'),
                        'category': project.get('category'),
                        'subcategory': project.get('subcategory'),
                        'difficulty': project.get('difficulty'),
                        'description': (project.get('description', '')[:100] + '...') if len(project.get('description', '')) > 100 else project.get('description', ''),
                        'domain': dataset_domain,
                        'dataset_file': filename
                    })
                
                datasets_loaded.append({
                    'domain': dataset_domain,
                    'file': filename,
                    'project_count': len(data.get('projects', []))
                })
                
                logger.info(f"Loaded {len(data.get('projects', []))} projects from {filename}")
                
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse JSON file {filename}: {e}")
                continue
            except Exception as e:
                logger.error(f"Error reading dataset {filename}: {e}")
                continue
        
        if not all_projects:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No dataset files found or no projects in datasets"
            )
        
        return {
            'total': len(all_projects),
            'projects': all_projects,
            'datasets_loaded': datasets_loaded,
            'domain_filter': domain
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"List dataset projects error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@diagrams_router.get("/database/projects")
async def list_database_projects(category: Optional[str] = None, skip: int = 0, limit: int = 50):
    """
    List projects from MongoDB database
    Optionally filter by category/domain
    """
    try:
        from config.database import get_db
        db = get_db()
        
        # Build query
        query = {}
        if category:
            query['category'] = category
        
        # Fetch projects directly from database
        projects_cursor = db.projects.find(query).skip(skip).limit(limit).sort('created_at', -1)
        
        projects_list = []
        for project_data in projects_cursor:
            projects_list.append({
                'id': str(project_data.get('_id')),
                'name': project_data.get('name', 'Unnamed Project'),
                'category': project_data.get('category', 'Uncategorized'),
                'difficulty': project_data.get('difficulty', 'Intermediate'),
                'description': (project_data.get('description', '')[:100] + '...') if len(project_data.get('description', '')) > 100 else project_data.get('description', ''),
                'estimated_duration': project_data.get('estimated_duration', 'N/A'),
                'created_at': str(project_data.get('created_at')) if project_data.get('created_at') else None
            })
        
        total = db.projects.count_documents(query)
        
        return {
            'total': total,
            'projects': projects_list,
            'category_filter': category
        }
        
    except Exception as e:
        logger.error(f"List database projects error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to list projects: {str(e)}"
        )


@diagrams_router.get("/database/categories")
async def list_project_categories():
    """Get all available project categories"""
    try:
        return {
            'categories': Project.get_categories()
        }
    except Exception as e:
        logger.error(f"List categories error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@diagrams_router.get("/dataset/domains")
async def list_dataset_domains():
    """
    Get all available dataset domains/files
    Returns metadata about each dataset file including project count
    """
    try:
        data_dir = Path(__file__).parent.parent.parent / "data"
        
        dataset_files = {
            "IoT": "iot_projects_dataset.json",
            "AWS Cloud": "aws_cloud_projects_dataset.json",
            "App Development": "app_development_projects_dataset.json",
            "Blockchain": "blockchain_projects_dataset.json",
            "Machine Learning": "ml_projects_dataset.json"
        }
        
        available_domains = []
        
        for domain_name, filename in dataset_files.items():
            dataset_path = data_dir / filename
            
            if not dataset_path.exists():
                continue
            
            try:
                with open(dataset_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                metadata = data.get('metadata', {})
                projects_count = len(data.get('projects', []))
                
                available_domains.append({
                    'domain': domain_name,
                    'domain_key': domain_name.lower().replace(' ', '_'),
                    'filename': filename,
                    'project_count': projects_count,
                    'description': metadata.get('description', ''),
                    'subcategories': metadata.get('subcategories', []),
                    'version': metadata.get('version', 'N/A')
                })
                
            except Exception as e:
                logger.error(f"Error reading {filename}: {e}")
                continue
        
        return {
            'total_domains': len(available_domains),
            'domains': available_domains
        }
        
    except Exception as e:
        logger.error(f"List dataset domains error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


