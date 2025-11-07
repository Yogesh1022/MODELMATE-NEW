"""
Paper Downloader - Download research papers from arXiv using R-Agent
"""

import requests
import feedparser
import urllib.parse
from pathlib import Path
from datetime import datetime
import re


class PaperDownloader:
    """Download research papers from arXiv"""
    
    def __init__(self):
        self.uploads_dir = Path("uploads")
        self.uploads_dir.mkdir(exist_ok=True)
    
    def search_arxiv(self, query, limit=5):
        """Search arXiv for papers"""
        base_url = "http://export.arxiv.org/api/query"
        encoded_query = urllib.parse.quote(query)
        search_query = f"search_query=all:{encoded_query}&start=0&max_results={limit}"
        full_url = f"{base_url}?{search_query}"
        
        try:
            feed = feedparser.parse(full_url)
            results = []
            
            for entry in feed.entries:
                title = entry.title
                abstract = entry.summary.replace("\n", " ").strip()
                authors = [author.name for author in entry.authors]
                year = entry.published.split("-")[0]
                url = entry.link
                
                # Get PDF URL
                pdf_url = None
                for link in entry.links:
                    if link.get('type') == 'application/pdf':
                        pdf_url = link.href
                        break
                
                if not pdf_url:
                    # Construct PDF URL from abstract page URL
                    pdf_url = url.replace('/abs/', '/pdf/') + '.pdf'
                
                results.append({
                    "title": title,
                    "authors": authors,
                    "abstract": abstract,
                    "year": year,
                    "url": url,
                    "pdf_url": pdf_url
                })
            
            return results
            
        except Exception as e:
            print(f"Error searching arXiv: {e}")
            return []
    
    def download_paper(self, paper_info, download_dir="uploads"):
        """Download paper PDF from arXiv"""
        try:
            pdf_url = paper_info.get('pdf_url')
            
            if not pdf_url:
                print("❌ No PDF URL available!")
                return None
            
            # Use custom download directory or default
            target_dir = Path(download_dir)
            target_dir.mkdir(parents=True, exist_ok=True)
            
            # Create safe filename
            title = paper_info.get('title', 'paper')
            safe_title = self.sanitize_filename(title)
            filename = f"{safe_title[:50]}_{paper_info['year']}.pdf"
            filepath = target_dir / filename
            
            # Download PDF
            response = requests.get(pdf_url, timeout=30)
            response.raise_for_status()
            
            # Save to file
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            return str(filepath)
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Download error: {e}")
            return None
        except Exception as e:
            print(f"❌ Error saving file: {e}")
            return None
    
    def sanitize_filename(self, filename):
        """Create safe filename from title"""
        # Remove invalid characters
        safe = re.sub(r'[<>:"/\\|?*]', '', filename)
        # Replace spaces with underscores
        safe = safe.replace(' ', '_')
        # Remove multiple underscores
        safe = re.sub(r'_+', '_', safe)
        # Limit length
        return safe[:100]
