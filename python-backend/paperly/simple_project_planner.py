"""
Simple Project Planner - Generates implementation plans from paper analysis
"""

from datetime import datetime, timedelta


class SimpleProjectPlanner:
    """Generate simple implementation plans for research papers"""
    
    def __init__(self):
        self.phase_templates = self.load_phase_templates()
    
    def load_phase_templates(self):
        """Load phase templates for different domains"""
        return {
            'Machine Learning': [
                {
                    'name': 'Research & Planning',
                    'duration': '2-3 months',
                    'goal': 'Understand theory and prepare environment',
                    'tasks': [
                        'Study research paper thoroughly',
                        'Setup development environment (Python, libraries)',
                        'Collect and prepare datasets',
                        'Review related work and papers',
                        'Define project scope and goals'
                    ]
                },
                {
                    'name': 'Core Implementation',
                    'duration': '4-6 months',
                    'goal': 'Build fundamental ML components',
                    'tasks': [
                        'Implement data preprocessing pipeline',
                        'Build baseline models',
                        'Develop core algorithms',
                        'Train initial models',
                        'Evaluate baseline performance'
                    ]
                },
                {
                    'name': 'Optimization & Enhancement',
                    'duration': '3-4 months',
                    'goal': 'Improve model performance',
                    'tasks': [
                        'Hyperparameter tuning',
                        'Feature engineering',
                        'Model optimization',
                        'Implement advanced techniques',
                        'Cross-validation and testing'
                    ]
                },
                {
                    'name': 'Application Development',
                    'duration': '2-3 months',
                    'goal': 'Build practical application',
                    'tasks': [
                        'Design user interface',
                        'Develop API endpoints',
                        'Integrate models with application',
                        'Create visualization dashboards',
                        'User testing and feedback'
                    ]
                },
                {
                    'name': 'Deployment & Documentation',
                    'duration': '1-2 months',
                    'goal': 'Deploy and document system',
                    'tasks': [
                        'Prepare production environment',
                        'Deploy application',
                        'Write comprehensive documentation',
                        'Create user guides',
                        'Setup monitoring and maintenance'
                    ]
                }
            ],
            'Natural Language Processing': [
                {
                    'name': 'Foundation Setup',
                    'duration': '2-3 months',
                    'goal': 'Setup and understand NLP fundamentals',
                    'tasks': [
                        'Study NLP concepts and paper',
                        'Setup NLP environment (NLTK, spaCy, etc.)',
                        'Prepare text corpora',
                        'Understand tokenization and preprocessing',
                        'Review language models'
                    ]
                },
                {
                    'name': 'NLP Pipeline Development',
                    'duration': '4-6 months',
                    'goal': 'Build core NLP processing',
                    'tasks': [
                        'Implement text preprocessing',
                        'Build tokenization pipeline',
                        'Develop text vectorization',
                        'Implement NLP models',
                        'Train language models'
                    ]
                },
                {
                    'name': 'Advanced NLP Implementation',
                    'duration': '3-4 months',
                    'goal': 'Implement advanced NLP techniques',
                    'tasks': [
                        'Implement transformers/BERT',
                        'Fine-tune pre-trained models',
                        'Optimize text processing',
                        'Implement attention mechanisms',
                        'Evaluate NLP metrics'
                    ]
                },
                {
                    'name': 'Application Integration',
                    'duration': '2-3 months',
                    'goal': 'Build NLP application',
                    'tasks': [
                        'Design text processing interface',
                        'Build NLP API',
                        'Create interactive demos',
                        'Implement real-time processing',
                        'User experience optimization'
                    ]
                },
                {
                    'name': 'Testing & Deployment',
                    'duration': '1-2 months',
                    'goal': 'Deploy NLP system',
                    'tasks': [
                        'Test on various text inputs',
                        'Deploy NLP models',
                        'Setup scalable infrastructure',
                        'Document NLP pipeline',
                        'Monitor performance'
                    ]
                }
            ],
            'Computer Vision': [
                {
                    'name': 'Vision Foundation',
                    'duration': '2-3 months',
                    'goal': 'Setup and understand CV fundamentals',
                    'tasks': [
                        'Study computer vision concepts',
                        'Setup CV environment (OpenCV, etc.)',
                        'Collect image datasets',
                        'Understand CNN architectures',
                        'Review image processing basics'
                    ]
                },
                {
                    'name': 'Image Processing Pipeline',
                    'duration': '4-6 months',
                    'goal': 'Build image processing system',
                    'tasks': [
                        'Implement image preprocessing',
                        'Build data augmentation pipeline',
                        'Develop CNN models',
                        'Train vision models',
                        'Implement feature extraction'
                    ]
                },
                {
                    'name': 'Advanced CV Techniques',
                    'duration': '3-4 months',
                    'goal': 'Implement advanced vision methods',
                    'tasks': [
                        'Implement transfer learning',
                        'Fine-tune pre-trained models',
                        'Object detection implementation',
                        'Image segmentation',
                        'Performance optimization'
                    ]
                },
                {
                    'name': 'Vision Application',
                    'duration': '2-3 months',
                    'goal': 'Build CV application',
                    'tasks': [
                        'Design image upload interface',
                        'Build real-time processing',
                        'Create visualization tools',
                        'Implement CV API',
                        'User interface development'
                    ]
                },
                {
                    'name': 'Production Deployment',
                    'duration': '1-2 months',
                    'goal': 'Deploy CV system',
                    'tasks': [
                        'Test with various images',
                        'Deploy CV models',
                        'Optimize for speed',
                        'Documentation',
                        'Monitoring setup'
                    ]
                }
            ]
        }
    
    def generate_plan(self, paper_analysis):
        """Generate project implementation plan"""
        domain = paper_analysis.get('domain', 'Machine Learning')
        complexity = paper_analysis.get('complexity', 'Intermediate')
        
        # Select appropriate template
        if 'NLP' in domain or 'Language' in domain:
            template_key = 'Natural Language Processing'
        elif 'Vision' in domain or 'Image' in domain:
            template_key = 'Computer Vision'
        else:
            template_key = 'Machine Learning'
        
        phases = self.phase_templates.get(template_key, self.phase_templates['Machine Learning'])
        
        # Customize phases based on analysis
        customized_phases = []
        for phase in phases:
            customized_phase = phase.copy()
            
            # Add paper-specific tasks
            key_concepts = paper_analysis.get('key_concepts', [])
            if key_concepts and len(customized_phase['tasks']) < 7:
                for concept in key_concepts[:2]:
                    customized_phase['tasks'].append(f'Implement {concept}')
            
            customized_phases.append(customized_phase)
        
        # Generate tech stack
        tech_stack = self.generate_tech_stack(paper_analysis)
        
        # Generate quick start guide
        quick_start = self.generate_quick_start(paper_analysis, template_key)
        
        # Estimate team size based on complexity
        team_sizes = {
            'Beginner': '2-3 developers',
            'Intermediate': '3-5 developers',
            'Advanced': '5-8 developers',
            'Expert': '8-12 developers'
        }
        
        # Calculate total duration
        total_months = sum(self.parse_duration(phase['duration'])[1] for phase in customized_phases)
        
        return {
            'overview': {
                'duration': f'{total_months} months',
                'complexity': complexity,
                'team_size': team_sizes.get(complexity, '3-5 developers'),
                'domain': domain
            },
            'phases': customized_phases,
            'tech_stack': tech_stack,
            'quick_start': quick_start,
            'generated_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    
    def parse_duration(self, duration_str):
        """Parse duration string like '2-3 months' to (min, max)"""
        try:
            parts = duration_str.split()
            if '-' in parts[0]:
                min_val, max_val = map(int, parts[0].split('-'))
                return (min_val, max_val)
            else:
                val = int(parts[0])
                return (val, val)
        except:
            return (1, 2)
    
    def generate_tech_stack(self, paper_analysis):
        """Generate recommended tech stack"""
        domain = paper_analysis.get('domain', 'Machine Learning')
        technologies = paper_analysis.get('technologies', [])
        
        # Base stack
        tech_stack = [
            'Python 3.8+',
            'Git for version control',
            'Jupyter Notebook for experimentation'
        ]
        
        # Add domain-specific technologies
        if 'NLP' in domain or 'Language' in domain:
            tech_stack.extend([
                'NLTK for basic NLP',
                'spaCy for advanced NLP',
                'Transformers (Hugging Face)',
                'Sentence Transformers for embeddings'
            ])
        elif 'Vision' in domain or 'Image' in domain:
            tech_stack.extend([
                'OpenCV for image processing',
                'PIL/Pillow for image manipulation',
                'TensorFlow or PyTorch',
                'Pre-trained vision models (ResNet, VGG)'
            ])
        else:
            tech_stack.extend([
                'NumPy for numerical computing',
                'Pandas for data manipulation',
                'Scikit-learn for ML algorithms',
                'Matplotlib/Seaborn for visualization'
            ])
        
        # Add technologies from paper
        for tech in technologies[:5]:
            if tech not in tech_stack:
                tech_stack.append(tech)
        
        # Add deployment tools
        tech_stack.extend([
            'Flask/FastAPI for API development',
            'Docker for containerization (optional)',
            'Git/GitHub for code management'
        ])
        
        return tech_stack
    
    def generate_quick_start(self, paper_analysis, domain_template):
        """Generate quick start guide"""
        domain = paper_analysis.get('domain', 'Machine Learning')
        
        quick_start = [
            'Read and understand the research paper thoroughly',
            'Install Python 3.8+ and required libraries (pip install -r requirements.txt)',
            'Setup development environment (VS Code, Jupyter, or PyCharm)',
            'Download or prepare datasets mentioned in the paper',
        ]
        
        if 'NLP' in domain or 'Language' in domain:
            quick_start.extend([
                'Download NLTK data: python -m nltk.downloader all',
                'Download spaCy model: python -m spacy download en_core_web_sm',
                'Prepare text corpus for training',
                'Start with basic text preprocessing and tokenization',
                'Implement baseline NLP model',
                'Gradually build more complex language models'
            ])
        elif 'Vision' in domain or 'Image' in domain:
            quick_start.extend([
                'Install OpenCV: pip install opencv-python',
                'Collect and organize image datasets',
                'Start with basic image preprocessing',
                'Implement simple CNN model',
                'Use transfer learning with pre-trained models',
                'Fine-tune models on your dataset'
            ])
        else:
            quick_start.extend([
                'Explore and analyze your dataset',
                'Implement data preprocessing pipeline',
                'Build baseline model with Scikit-learn',
                'Experiment with different algorithms',
                'Optimize hyperparameters',
                'Evaluate and compare models'
            ])
        
        quick_start.extend([
            'Document your code and experiments',
            'Version control with Git',
            'Test thoroughly before deployment',
            'Create simple demo/prototype first',
            'Iterate and improve based on results'
        ])
        
        return quick_start
