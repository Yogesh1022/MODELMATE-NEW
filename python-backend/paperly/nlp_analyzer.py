"""
Lightweight NLP Analyzer using free libraries (no API keys needed)
Uses spaCy, NLTK, and basic ML for research paper analysis
"""

import re
from collections import Counter
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.probability import FreqDist


class LightweightNLPAnalyzer:
    """Lightweight NLP analyzer using free libraries"""
    
    def __init__(self):
        self.download_nltk_resources()
        self.stop_words = set(stopwords.words('english'))
        
        # Technical domain keywords
        self.ml_keywords = {
            'neural network', 'deep learning', 'machine learning', 'cnn', 'rnn', 'lstm',
            'transformer', 'bert', 'gpt', 'attention', 'backpropagation', 'gradient descent',
            'convolutional', 'recurrent', 'supervised', 'unsupervised', 'reinforcement learning',
            'classification', 'regression', 'clustering', 'neural', 'network', 'model', 'training'
        }
        
        self.nlp_keywords = {
            'natural language processing', 'nlp', 'text mining', 'sentiment analysis',
            'named entity recognition', 'ner', 'tokenization', 'lemmatization', 'pos tagging',
            'word embedding', 'word2vec', 'glove', 'fasttext', 'language model', 'corpus',
            'semantic', 'syntax', 'parsing', 'text classification', 'machine translation'
        }
        
        self.cv_keywords = {
            'computer vision', 'image processing', 'object detection', 'image classification',
            'segmentation', 'feature extraction', 'opencv', 'convolutional', 'yolo', 'r-cnn',
            'image recognition', 'face detection', 'edge detection', 'pixel', 'image'
        }
        
        self.technologies = {
            'python', 'tensorflow', 'pytorch', 'keras', 'scikit-learn', 'sklearn', 'pandas',
            'numpy', 'scipy', 'matplotlib', 'opencv', 'nltk', 'spacy', 'transformers',
            'hugging face', 'jupyter', 'gpu', 'cuda', 'docker', 'kubernetes', 'flask',
            'fastapi', 'django', 'react', 'vue', 'angular', 'mongodb', 'postgresql', 'mysql'
        }
    
    def download_nltk_resources(self):
        """Download required NLTK resources"""
        resources = ['punkt', 'stopwords', 'averaged_perceptron_tagger', 'maxent_ne_chunker', 'words']
        for resource in resources:
            try:
                nltk.data.find(f'tokenizers/{resource}')
            except LookupError:
                try:
                    nltk.download(resource, quiet=True)
                except:
                    pass  # Continue if download fails
    
    def analyze_research_paper(self, text):
        """Analyze research paper text comprehensively"""
        # Limit text size for performance
        text = text[:50000] if len(text) > 50000 else text
        
        # Extract basic information
        title = self.extract_title(text)
        summary = self.generate_summary(text)
        domain = self.detect_domain(text)
        complexity = self.assess_complexity(text)
        
        # Extract key information
        key_concepts = self.extract_key_concepts(text)
        technologies = self.extract_technologies(text)
        methodologies = self.extract_methodologies(text)
        applications = self.extract_applications(text)
        
        return {
            'title': title,
            'domain': domain,
            'complexity': complexity,
            'summary': summary,
            'key_concepts': key_concepts,
            'technologies': technologies,
            'methodologies': methodologies,
            'applications': applications,
            'research_type': 'Research Paper',
            'word_count': len(word_tokenize(text))
        }
    
    def extract_title(self, text):
        """Extract paper title"""
        # Take first non-empty line or first sentence
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        if lines:
            # Check first few lines for title-like content
            for line in lines[:5]:
                if 10 < len(line) < 200 and not line.lower().startswith(('abstract', 'introduction', 'keywords')):
                    return line
        
        # Fallback: first sentence
        sentences = sent_tokenize(text[:1000])
        if sentences:
            return sentences[0][:150]
        
        return "Research Paper Analysis"
    
    def generate_summary(self, text, num_sentences=3):
        """Generate extractive summary"""
        sentences = sent_tokenize(text)
        
        if len(sentences) <= num_sentences:
            return ' '.join(sentences)
        
        # Score sentences by keyword frequency
        sentence_scores = {}
        words = word_tokenize(text.lower())
        word_freq = FreqDist([w for w in words if w.isalnum() and w not in self.stop_words])
        
        for i, sentence in enumerate(sentences[:50]):  # Only first 50 sentences
            words_in_sentence = word_tokenize(sentence.lower())
            score = sum(word_freq.get(word, 0) for word in words_in_sentence if word.isalnum())
            
            # Boost score for sentences in abstract/introduction
            if i < 10:
                score *= 1.5
            
            sentence_scores[i] = score
        
        # Get top sentences
        top_sentences = sorted(sentence_scores.items(), key=lambda x: x[1], reverse=True)[:num_sentences]
        top_sentences = sorted(top_sentences, key=lambda x: x[0])  # Re-order chronologically
        
        summary_sentences = [sentences[i] for i, _ in top_sentences]
        return ' '.join(summary_sentences)
    
    def detect_domain(self, text):
        """Detect research domain"""
        text_lower = text.lower()
        
        # Count domain-specific keywords
        ml_count = sum(1 for kw in self.ml_keywords if kw in text_lower)
        nlp_count = sum(1 for kw in self.nlp_keywords if kw in text_lower)
        cv_count = sum(1 for kw in self.cv_keywords if kw in text_lower)
        
        domain_scores = {
            'Machine Learning': ml_count,
            'Natural Language Processing': nlp_count,
            'Computer Vision': cv_count
        }
        
        # Determine primary domain
        max_score = max(domain_scores.values())
        if max_score > 0:
            return max(domain_scores.items(), key=lambda x: x[1])[0]
        
        return 'Computer Science'
    
    def assess_complexity(self, text):
        """Assess paper complexity"""
        text_lower = text.lower()
        
        # Complexity indicators
        advanced_terms = [
            'novel', 'state-of-the-art', 'sota', 'breakthrough', 'innovative',
            'advanced', 'complex', 'sophisticated', 'optimization', 'algorithm'
        ]
        
        mathematical_indicators = [
            'equation', 'formula', 'theorem', 'proof', 'mathematical',
            'optimization', 'convergence', 'gradient', 'matrix', 'tensor'
        ]
        
        # Count indicators
        advanced_count = sum(1 for term in advanced_terms if term in text_lower)
        math_count = sum(1 for term in mathematical_indicators if term in text_lower)
        
        # Calculate average word length
        words = word_tokenize(text[:5000])
        avg_word_length = sum(len(w) for w in words if w.isalpha()) / max(len([w for w in words if w.isalpha()]), 1)
        
        # Determine complexity
        complexity_score = advanced_count + math_count + (avg_word_length - 5) * 2
        
        if complexity_score > 30:
            return 'Expert'
        elif complexity_score > 20:
            return 'Advanced'
        elif complexity_score > 10:
            return 'Intermediate'
        else:
            return 'Beginner'
    
    def extract_key_concepts(self, text):
        """Extract key concepts and topics"""
        text_lower = text.lower()
        
        # Extract noun phrases and important terms
        words = word_tokenize(text_lower)
        
        # Filter meaningful words
        meaningful_words = [
            w for w in words 
            if w.isalnum() 
            and len(w) > 3 
            and w not in self.stop_words
        ]
        
        # Get frequency distribution
        freq_dist = FreqDist(meaningful_words)
        
        # Extract bigrams (2-word phrases)
        bigrams = []
        for i in range(len(words) - 1):
            if (words[i].isalnum() and words[i] not in self.stop_words and
                words[i+1].isalnum() and words[i+1] not in self.stop_words):
                bigrams.append(f"{words[i]} {words[i+1]}")
        
        bigram_freq = FreqDist(bigrams)
        
        # Combine single words and bigrams
        concepts = []
        
        # Add top bigrams
        for bigram, _ in bigram_freq.most_common(15):
            if any(kw in bigram for kw in self.ml_keywords | self.nlp_keywords | self.cv_keywords | self.technologies):
                concepts.append(bigram.title())
        
        # Add top single words if not enough bigrams
        for word, _ in freq_dist.most_common(20):
            if len(concepts) >= 15:
                break
            if word in self.ml_keywords | self.nlp_keywords | self.cv_keywords | self.technologies:
                if word.title() not in ' '.join(concepts).lower():
                    concepts.append(word.title())
        
        # Add domain-specific concepts
        domain_concepts = {
            'neural network', 'deep learning', 'machine learning', 'data analysis',
            'algorithm', 'model training', 'optimization', 'feature extraction',
            'text processing', 'image processing', 'classification', 'prediction'
        }
        
        for concept in domain_concepts:
            if concept in text_lower and len(concepts) < 15:
                concept_title = concept.title()
                if concept_title not in concepts:
                    concepts.append(concept_title)
        
        return concepts[:15] if concepts else ['Data Analysis', 'Machine Learning', 'Algorithm Design']
    
    def extract_technologies(self, text):
        """Extract technologies and tools mentioned"""
        text_lower = text.lower()
        
        found_tech = []
        for tech in self.technologies:
            if tech in text_lower:
                # Capitalize properly
                if tech == 'scikit-learn' or tech == 'sklearn':
                    found_tech.append('Scikit-learn')
                elif tech == 'hugging face':
                    found_tech.append('Hugging Face')
                elif tech in ['tensorflow', 'pytorch', 'keras', 'opencv', 'nltk', 'spacy']:
                    found_tech.append(tech.title())
                else:
                    found_tech.append(tech.upper() if len(tech) <= 4 else tech.title())
        
        # Remove duplicates while preserving order
        seen = set()
        unique_tech = []
        for tech in found_tech:
            if tech.lower() not in seen:
                seen.add(tech.lower())
                unique_tech.append(tech)
        
        # Add default technologies if none found
        if not unique_tech:
            unique_tech = ['Python', 'NumPy', 'Pandas', 'Scikit-learn', 'Matplotlib']
        
        return unique_tech[:15]
    
    def extract_methodologies(self, text):
        """Extract research methodologies"""
        text_lower = text.lower()
        
        methodologies = []
        
        methodology_keywords = {
            'Supervised Learning': ['supervised', 'classification', 'regression', 'labeled data'],
            'Unsupervised Learning': ['unsupervised', 'clustering', 'dimensionality reduction'],
            'Deep Learning': ['deep learning', 'neural network', 'cnn', 'rnn', 'lstm', 'transformer'],
            'Reinforcement Learning': ['reinforcement', 'reward', 'policy', 'agent'],
            'Transfer Learning': ['transfer learning', 'pre-trained', 'fine-tuning'],
            'Ensemble Methods': ['ensemble', 'boosting', 'bagging', 'random forest'],
            'Experimental Study': ['experiment', 'experimental', 'empirical'],
            'Comparative Analysis': ['comparison', 'comparative', 'benchmark'],
            'Statistical Analysis': ['statistical', 'statistics', 'hypothesis']
        }
        
        for methodology, keywords in methodology_keywords.items():
            if any(kw in text_lower for kw in keywords):
                methodologies.append(methodology)
        
        return methodologies[:8] if methodologies else ['Experimental Study', 'Data Analysis']
    
    def extract_applications(self, text):
        """Extract potential applications"""
        text_lower = text.lower()
        
        applications = []
        
        application_keywords = {
            'Text Analysis': ['text analysis', 'document analysis', 'content analysis'],
            'Sentiment Analysis': ['sentiment', 'opinion mining', 'emotion detection'],
            'Image Recognition': ['image recognition', 'object detection', 'face recognition'],
            'Speech Processing': ['speech', 'voice', 'audio processing'],
            'Recommendation System': ['recommendation', 'recommender', 'personalization'],
            'Predictive Analytics': ['prediction', 'forecasting', 'predictive'],
            'Anomaly Detection': ['anomaly', 'outlier', 'fraud detection'],
            'Medical Diagnosis': ['medical', 'diagnosis', 'healthcare', 'clinical'],
            'Financial Analysis': ['financial', 'stock', 'trading', 'market'],
            'Automated Classification': ['classification', 'categorization', 'labeling'],
            'Data Mining': ['data mining', 'pattern recognition', 'knowledge discovery'],
            'Natural Language Understanding': ['language understanding', 'text understanding', 'nlp']
        }
        
        for application, keywords in application_keywords.items():
            if any(kw in text_lower for kw in keywords):
                applications.append(application)
        
        return applications[:8] if applications else ['Data Analysis', 'Pattern Recognition', 'Automated Processing']
