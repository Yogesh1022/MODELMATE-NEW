"""
Complete Diagram Generation from Dataset
Generates all 6 diagram types: Class, Sequence, Use Case, ER, Flowchart, Workflow
"""

import json
import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from modules.diagram_generator.diagram_generator import generate_diagram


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
    """Generate Class Diagram from project data"""
    print("🔷 Generating Class Diagram...")
    
    title = project_data.get('name', 'Smart Home System')
    technologies = project_data.get('technologies', [])
    features = project_data.get('features', [])
    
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

note right of SmartHomeHub
  Central hub managing all
  smart home devices and
  automation rules
end note

note bottom of Device
  Base class for all
  smart home devices
  Technologies: {', '.join(technologies[:3])}
end note

@enduml"""
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_class_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ Class Diagram generated: {size:,} bytes")
        return True
    else:
        print(f"❌ Class Diagram generation failed")
        return False


def generate_sequence_diagram(project_data):
    """Generate Sequence Diagram"""
    print("\n🔷 Generating Sequence Diagram...")
    
    title = project_data.get('name', 'Smart Home System')
    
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

== Error Handling ==
User -> App: Control unavailable device
App -> Hub: Send command
Hub -> Controller: Forward command
Controller -> Light: Execute
Light --> Controller: Device unreachable
Controller --> Hub: Error Device offline
Hub -> Log: Log error
Hub --> App: Error response
App --> User: Device is offline

@enduml"""
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_sequence_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ Sequence Diagram generated: {size:,} bytes")
        return True
    else:
        print(f"❌ Sequence Diagram generation failed")
        return False


def generate_usecase_diagram(project_data):
    """Generate Use Case Diagram"""
    print("\n🔷 Generating Use Case Diagram...")
    
    title = project_data.get('name', 'Smart Home System')
    features = project_data.get('features', [])
    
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
rectangle "Smart Home Automation Hub" {{
  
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
Owner --> UC5
Owner --> UC6
Owner --> UC7
Owner --> UC8
Owner --> UC9
Owner --> UC10
Owner --> UC11
Owner --> UC12
Owner --> UC13
Owner --> UC14
Owner --> UC15
Owner --> UC16
Owner --> UC18
Owner --> UC19
Owner --> UC20
Owner --> UC21
Owner --> UC22
Owner --> UC24
Owner --> UC25

Family --> UC1
Family --> UC2
Family --> UC3
Family --> UC4
Family --> UC6
Family --> UC10
Family --> UC12

Guest --> UC1
Guest --> UC2
Guest --> UC23

Admin --> UC15
Admin --> UC16
Admin --> UC17
Admin --> UC18
Admin --> UC19
Admin --> UC24
Admin --> UC26

' System Actor Relationships
Voice --> UC20
Cloud --> UC21
Cloud --> UC13
Cloud --> UC14

' Use Case Extensions
UC7 ..> UC9 : <<include>>
UC7 ..> UC8 : <<include>>
UC1 ..> UC23 : <<include>>
UC15 ..> UC23 : <<include>>
UC19 ..> UC24 : <<include>>
UC4 ..> UC26 : <<include>>

' Use Case Generalizations
UC3 <|-- UC5 : <<extend>>
UC11 <|-- UC14 : <<extend>>

' Notes
note right of Owner
  Primary user with
  full system access
  and control
end note

note right of UC7
  Automation rules enable
  smart behavior based on
  triggers and conditions
end note

note bottom of UC23
  All sensitive operations
  require authentication
end note

@enduml"""
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_usecase_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ Use Case Diagram generated: {size:,} bytes")
        return True
    else:
        print(f"❌ Use Case Diagram generation failed")
        return False


def generate_er_diagram(project_data):
    """Generate ER (Entity-Relationship) Diagram"""
    print("\n🔷 Generating ER Diagram...")
    
    title = project_data.get('name', 'Smart Home System')
    
    plantuml_code = """@startuml
!theme plain
title Smart Home Automation Hub - Entity Relationship Diagram

' Define entities
entity "User" as user {
  * user_id : UUID <<PK>>
  --
  username : VARCHAR(100)
  email : VARCHAR(255)
  password_hash : VARCHAR(255)
  first_name : VARCHAR(50)
  last_name : VARCHAR(50)
  phone : VARCHAR(20)
  role : VARCHAR(20)
  is_active : BOOLEAN
  created_at : TIMESTAMP
  last_login : TIMESTAMP
}

entity "Project" as project {
  * project_id : VARCHAR(50) <<PK>>
  * user_id : UUID <<FK>>
  --
  name : VARCHAR(200)
  description : TEXT
  category : VARCHAR(50)
  subcategory : VARCHAR(50)
  difficulty : VARCHAR(20)
  status : VARCHAR(20)
  popularity : FLOAT
  created_at : TIMESTAMP
}

entity "Device" as device {
  * device_id : UUID <<PK>>
  * project_id : VARCHAR(50) <<FK>>
  --
  device_name : VARCHAR(100)
  device_type : VARCHAR(50)
  manufacturer : VARCHAR(100)
  model : VARCHAR(100)
  status : VARCHAR(20)
  ip_address : VARCHAR(45)
  room : VARCHAR(50)
  is_online : BOOLEAN
  last_connected : TIMESTAMP
}

entity "Sensor_Reading" as sensor {
  * reading_id : BIGINT <<PK>>
  * device_id : UUID <<FK>>
  --
  sensor_type : VARCHAR(50)
  value : FLOAT
  unit : VARCHAR(20)
  timestamp : TIMESTAMP
}

entity "Automation_Rule" as rule {
  * rule_id : UUID <<PK>>
  * project_id : VARCHAR(50) <<FK>>
  --
  rule_name : VARCHAR(100)
  description : TEXT
  trigger_type : VARCHAR(50)
  trigger_conditions : JSON
  actions : JSON
  is_active : BOOLEAN
  created_at : TIMESTAMP
}

entity "Event_Log" as log {
  * log_id : BIGINT <<PK>>
  * project_id : VARCHAR(50) <<FK>>
  --
  event_type : VARCHAR(50)
  event_data : JSON
  severity : VARCHAR(20)
  message : TEXT
  timestamp : TIMESTAMP
}

entity "Integration" as integration {
  * integration_id : UUID <<PK>>
  * project_id : VARCHAR(50) <<FK>>
  --
  service_name : VARCHAR(100)
  protocol : VARCHAR(50)
  endpoint : VARCHAR(255)
  is_active : BOOLEAN
  last_sync : TIMESTAMP
}

' Define relationships
user ||--o{ project : "owns"
project ||--o{ device : "contains"
project ||--o{ rule : "defines"
project ||--o{ log : "generates"
project ||--o{ integration : "connects"
device ||--o{ sensor : "produces"
device ||--o{ log : "logs"

note right of user
  User manages multiple
  smart home projects
end note

note right of project
  Each project represents
  a complete IoT solution
end note

note bottom of device
  Devices include sensors
  actuators and controllers
end note

@enduml"""
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_er_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ ER Diagram generated: {size:,} bytes")
        return True
    else:
        print(f"❌ ER Diagram generation failed")
        return False


def generate_flowchart_diagram(project_data):
    """Generate Flowchart Diagram"""
    print("\n🔷 Generating Flowchart Diagram...")
    
    title = project_data.get('name', 'Smart Home System')
    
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
    
    if (Max Attempts Exceeded?) then (yes)
      :Lock Account;
      :Send Security Alert;
      stop
    else (no)
      :Allow Retry;
      stop
    endif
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
          
          if (Cloud Sync Enabled?) then (yes)
            fork
              :Sync to Cloud;
            fork again
              :Continue Local Operation;
            end fork
          endif
          
        else (no)
          :Display Error;
          :Log Failure;
          :Retry Mechanism;
        endif
        
      else (no)
        :Show "Device Offline" Error;
        :Log Connectivity Issue;
      endif
      
    elseif (Create Automation) then
      :Open Automation Builder;
      :Define Trigger Event;
      
      repeat
        :Add Condition;
      repeat while (More Conditions?) is (yes)
      
      repeat
        :Add Action;
      repeat while (More Actions?) is (yes)
      
      :Set Rule Priority;
      :Enable/Disable Rule;
      :Save Automation Rule;
      :Activate Rule Engine;
      
    elseif (View Analytics) then
      :Select Time Range;
      :Query Historical Data;
      
      fork
        :Generate Energy Chart;
      fork again
        :Calculate Statistics;
      fork again
        :Create Usage Report;
      end fork
      
      :Display Analytics Dashboard;
      
    elseif (Configure Settings) then
      :Show Settings Menu;
      
      if (Setting Type?) then (Device)
        :Update Device Config;
        :Apply Changes;
      elseif (User) then
        :Modify Preferences;
        :Update Notifications;
      elseif (Security) then
        :Change Password;
        :Enable 2FA;
        :Review Access Logs;
      else (System)
        :Configure Hub Settings;
        :Update Firmware;
        :Manage Integrations;
      endif
      
      :Save Configuration;
      
    elseif (Add New Device) then
      :Enter Pairing Mode;
      :Scan for Devices;
      
      if (Device Found?) then (yes)
        :Verify Device;
        :Configure Device;
        :Add to Hub;
        :Test Connection;
        :Register in Database;
      else (no)
        :Show "No Device Found";
        :Troubleshooting Tips;
      endif
      
    else (Logout)
      :Clear Session Data;
      :Revoke Auth Token;
      :Return to Login;
      stop
    endif
    
    ' Background processes
    note right
      **Background Services:**
      - Heartbeat monitoring
      - Event logging
      - Rule evaluation
      - Cloud synchronization
      - Notification delivery
    end note
    
  repeat while (Continue Session?) is (yes)
}}

:User Logs Out;
:Clean Up Resources;

stop

note right
  **Smart Home Automation Hub**
  Complete System Flowchart
  
  **Key Features:**
  - Real-time device control
  - Automation rules
  - Analytics & monitoring
  - Cloud integration
  - Security management
end note

@enduml"""
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_flowchart_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ Flowchart Diagram generated: {size:,} bytes")
        return True
    else:
        print(f"❌ Flowchart Diagram generation failed")
        return False


def generate_workflow_diagram(project_data):
    """Generate Workflow Diagram (Team Workflow from dataset)"""
    print("\n🔷 Generating Workflow Diagram...")
    
    # Use the workflow diagram from the dataset
    plantuml_code = project_data['diagrams']['workflow']
    
    output_path = Path(__file__).parent.parent / "diagrams" / "smart_home_workflow_diagram.png"
    result = generate_diagram(plantuml_code, str(output_path))
    
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ Workflow Diagram generated: {size:,} bytes")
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
    print("\nDiagram Types:")
    print("  1. Class Diagram - System architecture and relationships")
    print("  2. Sequence Diagram - Interaction flows and messaging")
    print("  3. Use Case Diagram - User interactions and features")
    print("  4. ER Diagram - Database schema and relationships")
    print("  5. Flowchart Diagram - System logic and decision flow")
    print("  6. Workflow Diagram - Team collaboration workflow")
    
    # Load project data
    print("\n" + "=" * 80)
    print("📂 Loading project data from dataset...")
    project_data = load_project_from_dataset()
    print(f"✅ Loaded: {project_data['name']}")
    print(f"   Category: {project_data['category']} / {project_data['subcategory']}")
    print(f"   Difficulty: {project_data['difficulty']}")
    print(f"   Estimated Time: {project_data['estimatedTime']}")
    print(f"   Technologies: {', '.join(project_data['technologies'][:5])}")
    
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
        print(f"{status:12s} - {diagram_type}")
    
    print("\n" + "-" * 80)
    print(f"Total: {success_count}/{total_count} diagrams generated successfully")
    print(f"Success Rate: {(success_count/total_count)*100:.1f}%")
    
    # List all generated files
    print("\n" + "=" * 80)
    print("GENERATED FILES")
    print("=" * 80)
    
    diagrams_dir = Path(__file__).parent.parent / "diagrams"
    total_size = 0
    
    diagram_files = sorted(diagrams_dir.glob("smart_home_*.png"))
    
    for png_file in diagram_files:
        size = os.path.getsize(png_file)
        total_size += size
        print(f"📄 {png_file.name:45s} - {size:>10,} bytes")
    
    print("-" * 80)
    print(f"Total Files: {len(diagram_files)}")
    print(f"Total Size: {total_size:,} bytes ({total_size/1024:.2f} KB)")
    
    print("\n" + "=" * 80)
    if success_count == total_count:
        print("✅ ALL DIAGRAMS GENERATED SUCCESSFULLY!")
    else:
        print(f"⚠️  {total_count - success_count} DIAGRAM(S) FAILED")
    print("=" * 80)
    
    return success_count == total_count


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
