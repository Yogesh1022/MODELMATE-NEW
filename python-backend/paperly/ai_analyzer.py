import os
import json
import logging
import re
from together import Together
from typing import Dict, Any, List

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AIAnalyzer:
    """Handles AI-powered analysis of research papers using Together.AI"""
    
    def __init__(self, model: str = "meta-llama/Llama-3-8b-chat-hf", temperature: float = 0.7, max_tokens: int = 4000):
        self.client = None
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize Together.AI client"""
        api_key = os.getenv('TOGETHER_API_KEY')
        if api_key:
            self.client = Together(api_key=api_key)
            logger.info("Together.AI client initialized successfully.")
        else:
            logger.warning("TOGETHER_API_KEY not found in environment variables")
    
    def analyze_paper(self, text: str) -> Dict[str, Any]:
        """
        Analyze research paper and extract key information
        
        Args:
            text: Extracted text from the research paper
            
        Returns:
            Dictionary containing paper analysis
        """
        if not self.client:
            raise Exception("Together.AI client not initialized. Please provide API key.")
        
        try:
            # Chunk text if too long
            chunks = self._chunk_text(text, max_chunk_size=8000)
            logger.info(f"Text split into {len(chunks)} chunk(s) for analysis.")
            
            analyses = []
            for i, chunk in enumerate(chunks):
                logger.info(f"Analyzing chunk {i+1}/{len(chunks)}")
                analysis = self._analyze_chunk(chunk)
                analyses.append(analysis)
            
            # Aggregate analyses
            aggregated_analysis = self._aggregate_analyses(analyses)
            return aggregated_analysis
            
        except Exception as e:
            logger.error(f"Error in AI analysis: {e}")
            return self._create_fallback_analysis()
    
    def _analyze_chunk(self, text_chunk: str) -> Dict[str, Any]:
        """Analyze a single chunk of text with retry logic"""
        max_retries = 2
        for attempt in range(max_retries):
            try:
                analysis_prompt = self._create_analysis_prompt(text_chunk)
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {
                            "role": "system",
                            "content": "You are an expert research analyst specializing in converting academic papers into actionable project implementation plans. Provide detailed, structured analysis."
                        },
                        {
                            "role": "user",
                            "content": analysis_prompt
                        }
                    ],
                    max_tokens=self.max_tokens,
                    temperature=self.temperature
                )
                analysis_text = response.choices[0].message.content
                parsed_analysis = self._parse_analysis_response(analysis_text)
                if parsed_analysis:
                    return parsed_analysis
                else:
                    logger.warning(f"Attempt {attempt+1}: Parsed analysis is empty or invalid.")
            except Exception as e:
                logger.warning(f"Attempt {attempt+1} failed with error: {e}")
        logger.error("All attempts to analyze chunk failed, returning fallback analysis.")
        return self._create_fallback_analysis()
    
    def _chunk_text(self, text: str, max_chunk_size: int) -> List[str]:
        """Split text into chunks of approximately max_chunk_size characters, trying to split at sentence boundaries"""
        import re
        sentences = re.split(r'(?<=[.!?]) +', text)
        chunks = []
        current_chunk = ""
        for sentence in sentences:
            if len(current_chunk) + len(sentence) + 1 <= max_chunk_size:
                current_chunk += sentence + " "
            else:
                chunks.append(current_chunk.strip())
                current_chunk = sentence + " "
        if current_chunk:
            chunks.append(current_chunk.strip())
        return chunks
    
    def _aggregate_analyses(self, analyses: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Aggregate multiple chunk analyses into a single comprehensive analysis"""
        if not analyses:
            return self._create_fallback_analysis()
        
        # Initialize aggregated fields
        aggregated = {
            "title": "",
            "authors": set(),
            "abstract": "",
            "domain": set(),
            "research_type": set(),
            "year": "",
            "complexity": set(),
            "key_concepts": set(),
            "methodologies": set(),
            "technical_requirements": {
                "programming_languages": set(),
                "frameworks": set(),
                "hardware": set(),
                "datasets": set()
            },
            "applications": set(),
            "challenges": set(),
            "future_work": set()
        }
        
        for analysis in analyses:
            aggregated["title"] = aggregated["title"] or analysis.get("title", "")
            authors = analysis.get("authors", "")
            if authors:
                if isinstance(authors, list):
                    aggregated["authors"].update(authors)
                else:
                    aggregated["authors"].update([a.strip() for a in authors.split(",")])
            aggregated["abstract"] += analysis.get("abstract", "") + " "
            domain = analysis.get("domain", "")
            if domain:
                aggregated["domain"].add(domain)
            research_type = analysis.get("research_type", "")
            if research_type:
                aggregated["research_type"].add(research_type)
            aggregated["year"] = aggregated["year"] or analysis.get("year", "")
            complexity = analysis.get("complexity", "")
            if complexity:
                aggregated["complexity"].add(complexity)
            aggregated["key_concepts"].update(analysis.get("key_concepts", []))
            aggregated["methodologies"].update(analysis.get("methodologies", []))
            tech_req = analysis.get("technical_requirements", {})
            aggregated["technical_requirements"]["programming_languages"].update(tech_req.get("programming_languages", []))
            aggregated["technical_requirements"]["frameworks"].update(tech_req.get("frameworks", []))
            aggregated["technical_requirements"]["hardware"].update(tech_req.get("hardware", []))
            aggregated["technical_requirements"]["datasets"].update(tech_req.get("datasets", []))
            aggregated["applications"].update(analysis.get("applications", []))
            aggregated["challenges"].update(analysis.get("challenges", []))
            aggregated["future_work"].update(analysis.get("future_work", []))
        
        # Convert sets back to lists and strip abstract
        aggregated["authors"] = ", ".join(sorted(aggregated["authors"])) if aggregated["authors"] else "Not specified"
        aggregated["abstract"] = aggregated["abstract"].strip()
        aggregated["domain"] = ", ".join(sorted(aggregated["domain"])) if aggregated["domain"] else "Computer Science"
        aggregated["research_type"] = ", ".join(sorted(aggregated["research_type"])) if aggregated["research_type"] else "Research Paper"
        aggregated["complexity"] = ", ".join(sorted(aggregated["complexity"])) if aggregated["complexity"] else "Intermediate"
        aggregated["key_concepts"] = sorted(aggregated["key_concepts"])
        aggregated["methodologies"] = sorted(aggregated["methodologies"])
        aggregated["technical_requirements"] = {
            k: sorted(v) for k, v in aggregated["technical_requirements"].items()
        }
        aggregated["applications"] = sorted(aggregated["applications"])
        aggregated["challenges"] = sorted(aggregated["challenges"])
        aggregated["future_work"] = sorted(aggregated["future_work"])
        
        return aggregated
    
    def _create_analysis_prompt(self, text: str) -> str:
        """Create comprehensive analysis prompt with clearer instructions"""
        max_chars = 8000
        if len(text) > max_chars:
            text = text[:max_chars] + "..."
        
        prompt = f"""
Analyze the following research paper text and provide a detailed, accurate, and complete analysis strictly in JSON format.

RESEARCH PAPER TEXT:
{text}

Please respond ONLY with a JSON object matching the following structure exactly:

{{
    "title": "Paper title",
    "authors": "Author names separated by commas",
    "abstract": "Paper abstract or summary",
    "domain": "Research domain (e.g., NLP, Computer Vision, Machine Learning)",
    "research_type": "Type of research (e.g., Survey, Experimental, Theoretical)",
    "year": "Publication year if mentioned",
    "complexity": "Complexity level (Beginner/Intermediate/Advanced/Expert)",
    "key_concepts": ["List of key concepts and technologies"],
    "methodologies": ["Research methodologies mentioned"],
    "technical_requirements": {{
        "programming_languages": ["List of programming languages"],
        "frameworks": ["List of frameworks and libraries"],
        "hardware": ["Hardware requirements"],
        "datasets": ["Datasets mentioned"]
    }},
    "applications": ["Potential applications"],
    "challenges": ["Technical challenges mentioned"],
    "future_work": ["Future research directions"]
}}

Ensure the JSON is valid and parsable. Do not include any additional text or explanation outside the JSON.
"""
        return prompt
    
    def _parse_analysis_response(self, response_text: str) -> Dict[str, Any]:
        """Parse AI response and extract structured data with improved robustness"""
        try:
            # Attempt to extract JSON block using regex
            # Use a simpler regex to avoid unsupported recursive patterns
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                # Clean JSON string to fix common issues
                json_str = self._clean_json_string(json_str)
                try:
                    analysis = json.loads(json_str)
                    return analysis
                except json.JSONDecodeError as e:
                    logger.warning(f"JSON decoding failed after cleaning: {e}")
                    # Attempt to fix common JSON issues further
                    fixed_json_str = self._attempt_fix_json(json_str)
                    try:
                        analysis = json.loads(fixed_json_str)
                        return analysis
                    except json.JSONDecodeError as e2:
                        logger.error(f"JSON decoding failed after additional fixes: {e2}")
                        return self._create_structured_analysis_from_text(response_text)
            else:
                logger.warning("No JSON block found in AI response.")
                return self._create_structured_analysis_from_text(response_text)
        except Exception as e:
            logger.warning(f"Unexpected error during JSON parsing: {e}")
            return self._create_structured_analysis_from_text(response_text)
    
    def _clean_json_string(self, json_str: str) -> str:
        """Clean JSON string to fix common formatting issues"""
        # Remove trailing commas before closing brackets/braces
        json_str = re.sub(r',(\s*[}\]])', r'\1', json_str)
        # Replace single quotes with double quotes
        json_str = json_str.replace("'", '"')
        # Remove newlines inside strings to avoid JSON parse errors
        json_str = re.sub(r'\\n', ' ', json_str)
        return json_str
    
    def _create_structured_analysis_from_text(self, text: str) -> Dict[str, Any]:
        """Fallback: create structured analysis from unstructured text"""
        analysis = {
            "title": "Research Paper Analysis",
            "authors": "Not specified",
            "abstract": text[:500] + "..." if len(text) > 500 else text,
            "domain": "Computer Science",
            "research_type": "Research Paper",
            "year": "2024",
            "complexity": "Intermediate",
            "key_concepts": ["Machine Learning", "Data Analysis", "Implementation"],
            "methodologies": ["Experimental", "Comparative Analysis"],
            "technical_requirements": {
                "programming_languages": ["Python"],
                "frameworks": ["TensorFlow", "PyTorch", "Scikit-learn"],
                "hardware": ["GPU recommended", "8GB+ RAM"],
                "datasets": ["Custom dataset required"]
            },
            "applications": ["Research Implementation", "Practical Application"],
            "challenges": ["Data Quality", "Model Performance", "Scalability"],
            "future_work": ["Optimization", "Extension", "Real-world Deployment"]
        }
        return analysis
    def _attempt_fix_json(self, text: str) -> str:
        """Attempt to fix common JSON formatting issues in AI response"""
        fixed = text
        # Remove trailing commas before closing brackets/braces
        fixed = re.sub(r',(\s*[}\]])', r'\1', fixed)
        # Replace single quotes with double quotes
        fixed = fixed.replace("'", '"')
        # Remove newlines and tabs inside JSON strings
        fixed = re.sub(r'\\n|\\t', ' ', fixed)
        # Remove any non-JSON leading/trailing text
        start = fixed.find('{')
        end = fixed.rfind('}')
        if start != -1 and end != -1:
            fixed = fixed[start:end+1]
        return fixed
    
    def _create_fallback_analysis(self) -> Dict[str, Any]:
        """Create fallback analysis when AI analysis fails"""
        return {
            "title": "Research Paper",
            "authors": "Unknown",
            "abstract": "Analysis unavailable - please check your API configuration",
            "domain": "Computer Science",
            "research_type": "Research Paper",
            "year": "2024",
            "complexity": "Intermediate",
            "key_concepts": ["Research", "Implementation"],
            "methodologies": ["Analysis"],
            "technical_requirements": {
                "programming_languages": ["Python"],
                "frameworks": ["Standard libraries"],
                "hardware": ["Standard hardware"],
                "datasets": ["TBD"]
            },
            "applications": ["Research"],
            "challenges": ["Implementation"],
            "future_work": ["Development"]
        }
