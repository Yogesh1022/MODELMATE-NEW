"""
Paper Comparator - Compare multiple research papers and provide recommendations
"""

from collections import Counter


class PaperComparator:
    """Compare multiple research papers"""
    
    def __init__(self):
        self.complexity_weights = {
            'Beginner': 2,
            'Intermediate': 5,
            'Advanced': 7,
            'Expert': 10
        }
    
    def compare_papers(self, papers):
        """Compare multiple papers and generate recommendation"""
        comparison = {}
        
        # Complexity comparison
        comparison['complexity_scores'] = self.compare_complexity(papers)
        
        # Technology overlap
        comparison['technology_overlap'] = self.find_technology_overlap(papers)
        
        # Concept overlap
        comparison['concept_overlap'] = self.find_concept_overlap(papers)
        
        # Generate recommendation
        comparison['recommendation'] = self.generate_recommendation(papers)
        
        # Generate conclusion
        comparison['conclusion'] = self.generate_conclusion(papers, comparison)
        
        # Add chart data for visualization
        comparison['chart_data'] = self.generate_chart_data(papers, comparison)
        
        return comparison
    
    def compare_complexity(self, papers):
        """Compare papers by complexity"""
        scores = []
        
        for i, paper in enumerate(papers, 1):
            complexity = paper['analysis'].get('complexity', 'Intermediate')
            score = self.complexity_weights.get(complexity, 5)
            
            scores.append({
                'paper_num': i,
                'filename': paper['filename'],
                'complexity': complexity,
                'score': score
            })
        
        # Sort by score (ascending - easier first)
        scores.sort(key=lambda x: x['score'])
        
        return scores
    
    def find_technology_overlap(self, papers):
        """Find common technologies across papers"""
        all_technologies = []
        
        for paper in papers:
            technologies = paper['analysis'].get('technologies', [])
            all_technologies.extend([tech.lower() for tech in technologies])
        
        # Count occurrences
        tech_counter = Counter(all_technologies)
        
        # Return technologies that appear in multiple papers
        overlap = [(tech.title(), count) for tech, count in tech_counter.most_common() if count > 1]
        
        # If no overlap, return all technologies
        if not overlap:
            overlap = [(tech.title(), count) for tech, count in tech_counter.most_common(10)]
        
        return overlap
    
    def find_concept_overlap(self, papers):
        """Find common concepts across papers"""
        all_concepts = []
        
        for paper in papers:
            concepts = paper['analysis'].get('key_concepts', [])
            all_concepts.extend([concept.lower() for concept in concepts])
        
        # Count occurrences
        concept_counter = Counter(all_concepts)
        
        # Return concepts that appear in multiple papers
        overlap = [(concept.title(), count) for concept, count in concept_counter.most_common() if count > 1]
        
        # If no overlap, return all concepts
        if not overlap:
            overlap = [(concept.title(), count) for concept, count in concept_counter.most_common(10)]
        
        return overlap
    
    def generate_recommendation(self, papers):
        """Generate recommendation for best paper to implement"""
        scores = []
        
        for paper in papers:
            analysis = paper['analysis']
            
            # Calculate score based on multiple factors
            score = 0
            reasons = []
            
            # 1. Complexity (easier is better for implementation)
            complexity = analysis.get('complexity', 'Intermediate')
            complexity_score = self.complexity_weights.get(complexity, 5)
            
            if complexity in ['Beginner', 'Intermediate']:
                score += 3
                reasons.append(f"Manageable complexity level ({complexity})")
            elif complexity == 'Advanced':
                score += 2
                reasons.append(f"Challenging but achievable ({complexity})")
            else:
                score += 1
                reasons.append(f"High complexity ({complexity})")
            
            # 2. Number of technologies (more = better documented)
            tech_count = len(analysis.get('technologies', []))
            if tech_count >= 5:
                score += 2
                reasons.append(f"Well-documented with {tech_count} technologies")
            elif tech_count >= 3:
                score += 1
                reasons.append(f"Moderate technology stack ({tech_count} technologies)")
            
            # 3. Number of concepts (indicates comprehensiveness)
            concept_count = len(analysis.get('key_concepts', []))
            if concept_count >= 10:
                score += 2
                reasons.append(f"Comprehensive coverage ({concept_count} key concepts)")
            elif concept_count >= 5:
                score += 1
                reasons.append(f"Good concept coverage ({concept_count} concepts)")
            
            # 4. Domain popularity (NLP, ML, CV are well-supported)
            domain = analysis.get('domain', '')
            if any(x in domain.upper() for x in ['NLP', 'MACHINE LEARNING', 'COMPUTER VISION']):
                score += 2
                reasons.append(f"Popular domain with strong community support ({domain})")
            else:
                score += 1
            
            # 5. Application potential
            app_count = len(analysis.get('applications', []))
            if app_count >= 5:
                score += 1
                reasons.append(f"Multiple practical applications ({app_count} identified)")
            
            scores.append({
                'paper': paper,
                'filename': paper['filename'],
                'score': score,
                'reasons': reasons,
                'complexity': complexity
            })
        
        # Sort by score (descending)
        scores.sort(key=lambda x: x['score'], reverse=True)
        
        # Best paper
        best = scores[0]
        
        recommendation = {
            'best_paper': {
                'filename': best['filename'],
                'score': best['score'],
                'complexity': best['complexity']
            },
            'reasons': best['reasons']
        }
        
        # Runner-up if available
        if len(scores) > 1:
            runner = scores[1]
            recommendation['runner_up'] = {
                'filename': runner['filename'],
                'score': runner['score'],
                'complexity': runner['complexity']
            }
        
        return recommendation
    
    def generate_conclusion(self, papers, comparison):
        """Generate overall conclusion"""
        best = comparison['recommendation']['best_paper']
        num_papers = len(papers)
        
        # Get complexity distribution
        complexities = [p['analysis'].get('complexity', 'Intermediate') for p in papers]
        complexity_dist = Counter(complexities)
        
        # Get domain distribution
        domains = [p['analysis'].get('domain', 'Unknown') for p in papers]
        domain_dist = Counter(domains)
        most_common_domain = domain_dist.most_common(1)[0][0] if domain_dist else 'Unknown'
        
        # Common technologies
        tech_overlap = comparison.get('technology_overlap', [])
        common_tech = len([t for t in tech_overlap if t[1] > 1])
        
        conclusion = f"""
After comparing {num_papers} research papers, we recommend implementing '{best['filename']}' 
as your primary project. This paper scored {best['score']}/10 in our evaluation, 
demonstrating a {best['complexity'].lower()} complexity level which balances 
innovation with practical implementation feasibility.

The analyzed papers primarily focus on {most_common_domain}, with complexity 
ranging from {min(complexities)} to {max(complexities)}. We identified {common_tech} 
common technologies across multiple papers, suggesting a well-established 
technological foundation for implementation.

For optimal results, we recommend starting with the recommended paper and leveraging 
insights from the other papers to enhance specific features or address challenges. 
The implementation timeline is estimated at 12-18 months with a team of 3-5 developers, 
depending on your specific requirements and available resources.
        """.strip()
        
        return conclusion
    
    def generate_chart_data(self, papers, comparison):
        """Generate data for various comparison charts"""
        chart_data = {}
        
        # 1. Complexity Bar Chart
        complexity_chart = {
            'type': 'bar',
            'title': 'Paper Complexity Comparison',
            'labels': [],
            'data': [],
            'colors': []
        }
        
        complexity_colors = {
            'Beginner': '#4ade80',      # Green
            'Intermediate': '#60a5fa',  # Blue
            'Advanced': '#f59e0b',      # Orange
            'Expert': '#ef4444'         # Red
        }
        
        for paper in papers:
            complexity = paper['analysis'].get('complexity', 'Intermediate')
            score = self.complexity_weights.get(complexity, 5)
            filename = paper['filename']
            
            # Truncate filename for display
            display_name = filename[:30] + '...' if len(filename) > 30 else filename
            
            complexity_chart['labels'].append(display_name)
            complexity_chart['data'].append(score)
            complexity_chart['colors'].append(complexity_colors.get(complexity, '#6b7280'))
        
        chart_data['complexity_bar_chart'] = complexity_chart
        
        # 2. Technology Overlap Chart (Horizontal Bar)
        tech_overlap = comparison.get('technology_overlap', [])[:10]  # Top 10
        if tech_overlap:
            tech_chart = {
                'type': 'horizontal_bar',
                'title': 'Common Technologies Across Papers',
                'labels': [tech[0] for tech in tech_overlap],
                'data': [tech[1] for tech in tech_overlap],
                'color': '#8b5cf6'  # Purple
            }
            chart_data['technology_chart'] = tech_chart
        
        # 3. Concept Overlap Chart (Horizontal Bar)
        concept_overlap = comparison.get('concept_overlap', [])[:10]  # Top 10
        if concept_overlap:
            concept_chart = {
                'type': 'horizontal_bar',
                'title': 'Common Concepts Across Papers',
                'labels': [concept[0] for concept in concept_overlap],
                'data': [concept[1] for concept in concept_overlap],
                'color': '#06b6d4'  # Cyan
            }
            chart_data['concept_chart'] = concept_chart
        
        # 4. Recommendation Scores (Radar/Spider Chart)
        recommendation_scores = []
        for paper in papers:
            analysis = paper['analysis']
            filename = paper['filename']
            display_name = filename[:20] + '...' if len(filename) > 20 else filename
            
            # Calculate individual metric scores
            complexity = analysis.get('complexity', 'Intermediate')
            complexity_score = 10 - self.complexity_weights.get(complexity, 5)  # Invert for display
            
            tech_score = min(len(analysis.get('technologies', [])) * 1.5, 10)
            concept_score = min(len(analysis.get('key_concepts', [])) * 0.8, 10)
            app_score = min(len(analysis.get('applications', [])) * 1.2, 10)
            method_score = min(len(analysis.get('methodologies', [])) * 1.5, 10)
            
            recommendation_scores.append({
                'paper': display_name,
                'scores': {
                    'Ease of Implementation': round(complexity_score, 1),
                    'Technology Stack': round(tech_score, 1),
                    'Concept Coverage': round(concept_score, 1),
                    'Applications': round(app_score, 1),
                    'Methodologies': round(method_score, 1)
                }
            })
        
        chart_data['recommendation_radar'] = {
            'type': 'radar',
            'title': 'Multi-Dimensional Paper Comparison',
            'papers': recommendation_scores
        }
        
        # 5. Domain Distribution (Pie Chart)
        domains = [p['analysis'].get('domain', 'Unknown') for p in papers]
        domain_counter = Counter(domains)
        
        domain_chart = {
            'type': 'pie',
            'title': 'Domain Distribution',
            'labels': list(domain_counter.keys()),
            'data': list(domain_counter.values()),
            'colors': ['#f43f5e', '#8b5cf6', '#06b6d4', '#10b981', '#f59e0b']
        }
        chart_data['domain_pie_chart'] = domain_chart
        
        # 6. Word Count Comparison (Bar Chart)
        word_count_chart = {
            'type': 'bar',
            'title': 'Paper Length Comparison (Word Count)',
            'labels': [],
            'data': [],
            'color': '#14b8a6'  # Teal
        }
        
        for paper in papers:
            word_count = paper['analysis'].get('word_count', 0)
            filename = paper['filename']
            display_name = filename[:30] + '...' if len(filename) > 30 else filename
            
            word_count_chart['labels'].append(display_name)
            word_count_chart['data'].append(word_count)
        
        chart_data['word_count_chart'] = word_count_chart
        
        # 7. Technology Count per Paper (Bar Chart)
        tech_count_chart = {
            'type': 'bar',
            'title': 'Number of Technologies per Paper',
            'labels': [],
            'data': [],
            'color': '#ec4899'  # Pink
        }
        
        for paper in papers:
            tech_count = len(paper['analysis'].get('technologies', []))
            filename = paper['filename']
            display_name = filename[:30] + '...' if len(filename) > 30 else filename
            
            tech_count_chart['labels'].append(display_name)
            tech_count_chart['data'].append(tech_count)
        
        chart_data['tech_count_chart'] = tech_count_chart
        
        # 8. Summary Statistics
        chart_data['summary_stats'] = {
            'total_papers': len(papers),
            'total_technologies': len(set(tech.lower() for p in papers for tech in p['analysis'].get('technologies', []))),
            'total_concepts': len(set(concept.lower() for p in papers for concept in p['analysis'].get('key_concepts', []))),
            'avg_word_count': sum(p['analysis'].get('word_count', 0) for p in papers) // len(papers),
            'complexity_distribution': dict(Counter([p['analysis'].get('complexity', 'Unknown') for p in papers]))
        }
        
        # 9. Multi-Dimensional Comparison (Grouped Bar Chart Data)
        multi_dim_comparison = {
            'type': 'grouped_bar',
            'title': 'Multi-Dimensional Paper Comparison',
            'paper_count': len(papers),
            'metrics': [
                {
                    'name': 'Complexity Score',
                    'papers': []
                },
                {
                    'name': 'Technology Count',
                    'papers': []
                },
                {
                    'name': 'Concept Richness',
                    'papers': []
                },
                {
                    'name': 'Relevance Score',
                    'papers': []
                }
            ],
            'paper_colors': ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899']
        }
        
        complexity_map = {'Beginner': 2.5, 'Intermediate': 5, 'Advanced': 7.5, 'Expert': 10}
        
        for idx, paper in enumerate(papers):
            filename = paper['filename']
            display_name = filename[:20] + '...' if len(filename) > 20 else filename
            
            # Complexity score (0-10)
            complexity = paper['analysis'].get('complexity', 'Intermediate')
            complexity_score = complexity_map.get(complexity, 5)
            
            # Technology count (normalized to 0-10)
            tech_count = len(paper['analysis'].get('technologies', []))
            tech_score = min(10, (tech_count / 5) * 10)  # 5 techs = 10/10
            
            # Concept richness (normalized to 0-10)
            concept_count = len(paper['analysis'].get('key_concepts', []))
            concept_score = min(10, (concept_count / 10) * 10)  # 10 concepts = 10/10
            
            # Relevance score (from comparison scores if available, default 7)
            relevance_score = 7.0
            if 'scores' in comparison:
                paper_scores = [s for s in comparison['scores'] if s['filename'] == filename]
                if paper_scores:
                    relevance_score = paper_scores[0].get('score', 7.0)
            
            paper_data = {
                'name': display_name,
                'fullname': filename,
                'color': multi_dim_comparison['paper_colors'][idx % len(multi_dim_comparison['paper_colors'])]
            }
            
            multi_dim_comparison['metrics'][0]['papers'].append({**paper_data, 'value': round(complexity_score, 1)})
            multi_dim_comparison['metrics'][1]['papers'].append({**paper_data, 'value': round(tech_score, 1)})
            multi_dim_comparison['metrics'][2]['papers'].append({**paper_data, 'value': round(concept_score, 1)})
            multi_dim_comparison['metrics'][3]['papers'].append({**paper_data, 'value': round(relevance_score, 1)})
        
        chart_data['multi_dimensional_comparison'] = multi_dim_comparison
        
        return chart_data
