"""
Real Diagram Generation Test
Tests diagram generation using an actual project from the IoT dataset
"""
import json
import os
import sys
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules.diagram_generator.diagram_generator import generate_diagram

# Load the IoT dataset
def load_project_from_dataset():
    """Load the Smart Home Automation Hub project from dataset"""
    dataset_path = os.path.join('..', 'data', 'iot_projects_dataset.json')
    
    with open(dataset_path, 'r') as f:
        data = json.load(f)
    
    # Get the first Smart Home project
    project = data['projects'][0]
    return project

def generate_class_diagram(project):
    """Generate a class diagram for the Smart Home project"""
    
    class_diagram_uml = f"""
@startuml
!theme plain
title {project['name']} - Class Diagram

package "Device Layer" {{
    class Device {{
        - deviceId: String
        - name: String
        - status: Boolean
        - lastUpdate: DateTime
        + turnOn(): void
        + turnOff(): void
        + getStatus(): Boolean
    }}
    
    class SmartLight extends Device {{
        - brightness: Integer
        - color: RGB
        + setBrightness(level: int): void
        + setColor(color: RGB): void
    }}
    
    class SmartThermostat extends Device {{
        - temperature: Float
        - mode: String
        + setTemperature(temp: float): void
        + setMode(mode: String): void
    }}
    
    class SmartLock extends Device {{
        - locked: Boolean
        - accessCode: String
        + lock(): void
        + unlock(code: String): void
    }}
}}

package "Controller Layer" {{
    class DeviceController {{
        - devices: List<Device>
        + addDevice(device: Device): void
        + removeDevice(deviceId: String): void
        + controlDevice(deviceId: String, command: String): void
    }}
    
    class AutomationEngine {{
        - scenes: List<Scene>
        - schedules: List<Schedule>
        + executeScene(sceneId: String): void
        + addSchedule(schedule: Schedule): void
    }}
}}

package "Communication Layer" {{
    class ZigbeeProtocol {{
        + connect(): void
        + sendCommand(command: String): void
    }}
    
    class ZWaveProtocol {{
        + connect(): void
        + sendCommand(command: String): void
    }}
    
    class WiFiProtocol {{
        + connect(): void
        + sendCommand(command: String): void
    }}
}}

package "Application Layer" {{
    class MobileApp {{
        - userId: String
        + login(): void
        + viewDevices(): List<Device>
        + controlDevice(deviceId: String): void
    }}
    
    class VoiceAssistant {{
        - provider: String
        + processCommand(command: String): void
    }}
}}

DeviceController "1" *-- "many" Device
AutomationEngine "1" -- "many" Device
Device "1" -- "1" ZigbeeProtocol
Device "1" -- "1" ZWaveProtocol
Device "1" -- "1" WiFiProtocol
MobileApp "1" -- "1" DeviceController
VoiceAssistant "1" -- "1" DeviceController

@enduml
"""
    
    output_path = generate_diagram(class_diagram_uml, "smart_home_class_diagram.png")
    return output_path

def generate_sequence_diagram(project):
    """Generate a sequence diagram for device control flow"""
    
    sequence_diagram_uml = f"""
@startuml
!theme plain
title {project['name']} - Device Control Sequence

actor User
participant "Mobile App" as App
participant "Device Controller" as Controller
participant "Communication Protocol" as Protocol
participant "Smart Device" as Device
database "Event Log" as Log

User -> App: Open app
activate App
App -> App: Authenticate user
App -> Controller: Request device list
activate Controller
Controller -> App: Return device list
deactivate Controller

User -> App: Select device\\n(Smart Light)
User -> App: Turn on light

App -> Controller: Send command\\n(deviceId, "turnOn")
activate Controller

Controller -> Protocol: Format command\\nfor Zigbee
activate Protocol

Protocol -> Device: Send Zigbee\\ncommand
activate Device

Device -> Device: Process command
Device -> Device: Turn on light

Device -> Protocol: Acknowledge
deactivate Device

Protocol -> Controller: Command successful
deactivate Protocol

Controller -> Log: Log event
activate Log
Log -> Controller: Event logged
deactivate Log

Controller -> App: Update device status
deactivate Controller

App -> User: Display updated status\\n(Light ON)
deactivate App

@enduml
"""
    
    output_path = generate_diagram(sequence_diagram_uml, "smart_home_sequence_diagram.png")
    return output_path

def generate_use_case_diagram(project):
    """Generate a use case diagram for the Smart Home system"""
    
    use_case_diagram_uml = f"""
@startuml
!theme plain
title {project['name']} - Use Case Diagram

left to right direction

actor "Homeowner" as User
actor "Voice Assistant" as Voice
actor "Mobile App" as App
actor "Automation System" as Auto

rectangle "Smart Home System" {{
    usecase "Control Devices" as UC1
    usecase "Monitor Energy" as UC2
    usecase "Set Schedules" as UC3
    usecase "Create Scenes" as UC4
    usecase "Manage Security" as UC5
    usecase "Voice Commands" as UC6
    usecase "Remote Access" as UC7
    usecase "Receive Alerts" as UC8
    usecase "View History" as UC9
    usecase "Add/Remove Devices" as UC10
}}

User --> UC1
User --> UC2
User --> UC3
User --> UC4
User --> UC5
User --> UC7
User --> UC8
User --> UC9
User --> UC10

Voice --> UC6
UC6 ..> UC1 : <<includes>>

App --> UC7
UC7 ..> UC1 : <<includes>>

Auto --> UC3
Auto --> UC4

UC5 ..> UC8 : <<includes>>
UC2 ..> UC9 : <<includes>>

@enduml
"""
    
    output_path = generate_diagram(use_case_diagram_uml, "smart_home_usecase_diagram.png")
    return output_path

def generate_deployment_diagram(project):
    """Generate a deployment diagram showing system architecture"""
    
    deployment_diagram_uml = f"""
@startuml
!theme plain
title {project['name']} - Deployment Diagram

node "User Devices" {{
    artifact "Mobile App" as MA
    artifact "Web Browser" as WB
}}

node "Cloud Services" {{
    artifact "API Gateway" as API
    artifact "Auth Service" as Auth
    artifact "Device Service" as DS
    artifact "Analytics Service" as Analytics
    database "Cloud Database" as CloudDB
}}

node "Home Network" {{
    node "Hub Controller" {{
        artifact "Controller App" as CA
        artifact "Automation Engine" as AE
        database "Local Database" as LocalDB
    }}
    
    node "IoT Devices" {{
        artifact "Zigbee Devices" as ZD
        artifact "Z-Wave Devices" as ZW
        artifact "WiFi Devices" as WD
    }}
}}

cloud "Internet" as Internet

MA --> Internet
WB --> Internet
Internet --> API

API --> Auth
API --> DS
API --> Analytics

DS --> CloudDB
Analytics --> CloudDB

API ..> CA : HTTPS/WebSocket
CA --> AE
CA --> LocalDB
AE --> LocalDB

CA --> ZD : Zigbee Protocol
CA --> ZW : Z-Wave Protocol
CA --> WD : WiFi/MQTT

note right of CA
  Local processing for
  low-latency control
end note

note right of CloudDB
  Cloud backup and
  remote access
end note

@enduml
"""
    
    output_path = generate_diagram(deployment_diagram_uml, "smart_home_deployment_diagram.png")
    return output_path

def main():
    """Main function to generate all diagrams"""
    print("=" * 80)
    print("REAL DIAGRAM GENERATION TEST - Smart Home Automation Hub")
    print("=" * 80)
    print()
    
    # Load project
    print("📁 Loading project from dataset...")
    project = load_project_from_dataset()
    print(f"✅ Loaded: {project['name']}")
    print(f"   ID: {project['id']}")
    print(f"   Category: {project['subcategory']}")
    print(f"   Technologies: {', '.join(project['tags'][:3])}")
    print()
    
    # Generate diagrams
    diagrams = []
    
    print("🎨 Generating diagrams...")
    print()
    
    try:
        # Class Diagram
        print("1️⃣  Generating Class Diagram...")
        class_path = generate_class_diagram(project)
        diagrams.append(("Class Diagram", class_path))
        print(f"   ✅ Generated: {class_path}")
        print()
        
        # Sequence Diagram
        print("2️⃣  Generating Sequence Diagram...")
        sequence_path = generate_sequence_diagram(project)
        diagrams.append(("Sequence Diagram", sequence_path))
        print(f"   ✅ Generated: {sequence_path}")
        print()
        
        # Use Case Diagram
        print("3️⃣  Generating Use Case Diagram...")
        usecase_path = generate_use_case_diagram(project)
        diagrams.append(("Use Case Diagram", usecase_path))
        print(f"   ✅ Generated: {usecase_path}")
        print()
        
        # Deployment Diagram
        print("4️⃣  Generating Deployment Diagram...")
        deployment_path = generate_deployment_diagram(project)
        diagrams.append(("Deployment Diagram", deployment_path))
        print(f"   ✅ Generated: {deployment_path}")
        print()
        
    except Exception as e:
        print(f"❌ Error generating diagrams: {e}")
        return
    
    # Summary
    print("=" * 80)
    print("📊 DIAGRAM GENERATION SUMMARY")
    print("=" * 80)
    print()
    print(f"Project: {project['name']}")
    print(f"Total Diagrams Generated: {len(diagrams)}")
    print()
    print("Generated Diagrams:")
    for i, (name, path) in enumerate(diagrams, 1):
        file_exists = "✅" if os.path.exists(path) else "❌"
        file_size = os.path.getsize(path) if os.path.exists(path) else 0
        print(f"  {i}. {name}")
        print(f"     Status: {file_exists}")
        print(f"     Path: {path}")
        print(f"     Size: {file_size:,} bytes")
        print()
    
    print("=" * 80)
    print("✨ Diagram generation completed successfully!")
    print("=" * 80)

if __name__ == "__main__":
    main()
