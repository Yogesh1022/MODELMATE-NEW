"""
Mock data for testing when MongoDB is not available
"""

SAMPLE_PROJECTS = [
    {
        "_id": "6666666666666666666666aa",
        "title": "Artificial Intelligent",
        "description": "Comprehensive AI development project with machine learning capabilities",
        "version": "1.0.0",
        "focus_domain": "Artificial Intelligence",
        "subcategories": ["Machine Learning", "Deep Learning", "Natural Language Processing"],
        "ai_subcategories": {
            "machine_learning": {
                "supervised_learning": ["Classification", "Regression"],
                "unsupervised_learning": ["Clustering", "Dimensionality Reduction"]
            },
            "deep_learning": {
                "neural_networks": ["CNN", "RNN", "LSTM"],
                "frameworks": ["TensorFlow", "PyTorch"]
            }
        },
        "projects": [
            {
                "id": "ai_001",
                "name": "Smart Recommendation Engine",
                "category": "Machine Learning",
                "description": "AI-powered recommendation system using collaborative filtering",
                "difficulty": "Intermediate",
                "technologies": ["Python", "TensorFlow", "Pandas", "Scikit-learn"]
            },
            {
                "id": "ai_002", 
                "name": "Computer Vision System",
                "category": "Deep Learning",
                "description": "Image recognition and object detection system",
                "difficulty": "Advanced",
                "technologies": ["Python", "OpenCV", "TensorFlow", "YOLO"]
            },
            {
                "id": "ai_003",
                "name": "Natural Language Processor",
                "category": "NLP",
                "description": "Text analysis and sentiment recognition system",
                "difficulty": "Intermediate", 
                "technologies": ["Python", "NLTK", "spaCy", "Transformers"]
            }
        ],
        "total_projects": 3,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-01T00:00:00Z"
    },
    {
        "_id": "6666666666666666666666bb",
        "title": "Web Development",
        "description": "Modern web development with React and Node.js",
        "version": "2.0.0",
        "focus_domain": "Web Development",
        "subcategories": ["Frontend", "Backend", "Full Stack"],
        "projects": [
            {
                "id": "web_001",
                "name": "E-commerce Platform",
                "category": "Full Stack",
                "description": "Complete online shopping platform with payment integration",
                "difficulty": "Advanced",
                "technologies": ["React", "Node.js", "MongoDB", "Stripe"]
            },
            {
                "id": "web_002",
                "name": "Real-time Chat App",
                "category": "Full Stack", 
                "description": "Live messaging application with WebSocket support",
                "difficulty": "Intermediate",
                "technologies": ["React", "Socket.io", "Express", "PostgreSQL"]
            }
        ],
        "total_projects": 2,
        "created_at": "2024-01-02T00:00:00Z",
        "updated_at": "2024-01-02T00:00:00Z"
    },
    {
        "_id": "6666666666666666666666cc",
        "title": "Mobile Development",
        "description": "Cross-platform mobile applications",
        "version": "1.5.0",
        "focus_domain": "Mobile Development",
        "subcategories": ["iOS", "Android", "Cross-Platform"],
        "projects": [
            {
                "id": "mobile_001",
                "name": "Fitness Tracker App",
                "category": "Cross-Platform",
                "description": "Health and fitness monitoring application",
                "difficulty": "Intermediate",
                "technologies": ["React Native", "Firebase", "Health APIs"]
            }
        ],
        "total_projects": 1,
        "created_at": "2024-01-03T00:00:00Z",
        "updated_at": "2024-01-03T00:00:00Z"
    }
]

def get_all_projects():
    """Return all sample projects"""
    return SAMPLE_PROJECTS

def get_project_by_title(title):
    """Find project by title (case insensitive)"""
    for project in SAMPLE_PROJECTS:
        if project['title'].lower() == title.lower():
            return project
    return None

def get_project_by_id(project_id):
    """Find project by ID"""
    for project in SAMPLE_PROJECTS:
        if project['_id'] == project_id:
            return project
    return None
