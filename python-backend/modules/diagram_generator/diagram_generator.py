import os
import requests
import zlib
from pymongo import MongoClient

# ---------------- PlantUML Encoding ---------------- #
def encode_plantuml(uml_text):
    """Compress and encode PlantUML text for server URL"""
    zlibbed_str = zlib.compress(uml_text.encode("utf-8"))
    compressed = zlibbed_str[2:-4]
    return encode_base64(compressed)

def encode_base64(data):
    """PlantUML custom base64 encoding"""
    alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
    res = ""
    for i in range(0, len(data), 3):
        if i + 2 == len(data):
            res += alphabet[data[i] >> 2]
            res += alphabet[((data[i] & 0x3) << 4) | (data[i + 1] >> 4)]
            res += alphabet[(data[i + 1] & 0xF) << 2]
        elif i + 1 == len(data):
            res += alphabet[data[i] >> 2]
            res += alphabet[(data[i] & 0x3) << 4]
        else:
            res += alphabet[data[i] >> 2]
            res += alphabet[((data[i] & 0x3) << 4) | (data[i + 1] >> 4)]
            res += alphabet[((data[i + 1] & 0xF) << 2) | (data[i + 2] >> 6)]
            res += alphabet[data[i + 2] & 0x3F]
    return res

# ---------------- MongoDB Connection ---------------- #
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = "modelmate"
COLLECTION_NAME = "projects"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

# ---------------- Diagram Generator ---------------- #
def generate_diagram(uml_code, output_file="diagram.png"):
    """Send UML code to PlantUML server and save PNG"""
    output_dir = "diagrams"
    os.makedirs(output_dir, exist_ok=True)

    encoded = encode_plantuml(uml_code)
    url = f"http://www.plantuml.com/plantuml/png/{encoded}"
    response = requests.get(url)

    if response.status_code == 200:
        output_path = os.path.join(output_dir, output_file)
        with open(output_path, "wb") as f:
            f.write(response.content)
        return output_path
    else:
        raise Exception(f"Failed to generate diagram ({response.status_code})")

# ---------------- Project & Diagram Logic ---------------- #
def get_projects():
    """Return all projects from MongoDB"""
    return list(collection.find({}, {"_id": 0}))

def get_project_by_id(project_id):
    """Return a single project by ID"""
    return collection.find_one({"id": project_id}, {"_id": 0})

def get_diagrams_for_project(project_id):
    """Return diagrams dict for a project"""
    proj = get_project_by_id(project_id)
    if proj:
        return proj.get("diagrams", {})
    return {}

def generate_all_diagrams_for_project(project_id):
    """Generate all diagrams for a project and return file paths"""
    diagrams = get_diagrams_for_project(project_id)
    proj = get_project_by_id(project_id)
    if not proj:
        raise Exception("Project not found")
    results = {}
    for diag_type, uml_code in diagrams.items():
        output_file = f"{proj['id']}_{diag_type}.png"
        path = generate_diagram(uml_code, output_file)
        results[diag_type] = path
    return results

def generate_single_diagram_for_project(project_id, diag_type):
    diagrams = get_diagrams_for_project(project_id)
    proj = get_project_by_id(project_id)
    if not proj:
        raise Exception("Project not found")
    uml_code = diagrams.get(diag_type)
    if not uml_code:
        raise Exception("Diagram type not found")
    output_file = f"{proj['id']}_{diag_type}.png"
    return generate_diagram(uml_code, output_file)
