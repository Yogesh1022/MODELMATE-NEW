"""
Paperly API - Research Paper Analysis API Endpoints
Provides endpoints for paper search, download, analysis, and comparison
"""

from fastapi import APIRouter, HTTPException, UploadFile, File
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import os
import sys
from pathlib import Path

# Add paperly directory to path
paperly_path = Path(__file__).parent.parent / "paperly"
sys.path.insert(0, str(paperly_path))

try:
    from pdf_processor import PDFProcessor
    from nlp_analyzer import LightweightNLPAnalyzer
    from paper_downloader import PaperDownloader
    from paper_comparator import PaperComparator
    from simple_project_planner import SimpleProjectPlanner
except ImportError as e:
    print(f"Error importing Paperly modules: {e}")
    print(f"Paperly path: {paperly_path}")

router = APIRouter(prefix="/api/paperly", tags=["paperly"])

# Initialize Paperly components
pdf_processor = PDFProcessor()
nlp_analyzer = LightweightNLPAnalyzer()
paper_downloader = PaperDownloader()
paper_comparator = PaperComparator()
project_planner = SimpleProjectPlanner()

# Request/Response Models
class SearchRequest(BaseModel):
    query: str
    limit: int = 5

class DownloadRequest(BaseModel):
    paper_info: Dict[str, Any]

class AnalyzePathRequest(BaseModel):
    filepath: str

class CompareRequest(BaseModel):
    papers: List[Dict[str, Any]]


@router.get("/health")
async def health_check():
    """Check if Paperly API is running"""
    return {
        "status": "healthy",
        "message": "Paperly API is running",
        "modules": {
            "pdf_processor": pdf_processor is not None,
            "nlp_analyzer": nlp_analyzer is not None,
            "paper_downloader": paper_downloader is not None,
            "paper_comparator": paper_comparator is not None,
        }
    }


@router.post("/search")
async def search_arxiv(request: SearchRequest):
    """
    Search for research papers on ArXiv
    
    Args:
        query: Search query string
        limit: Maximum number of results (default: 5)
    
    Returns:
        List of papers with metadata
    """
    try:
        results = paper_downloader.search_arxiv(request.query, request.limit)
        
        return {
            "success": True,
            "query": request.query,
            "count": len(results),
            "results": results
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")


@router.post("/download")
async def download_paper(request: DownloadRequest):
    """
    Download a research paper from ArXiv
    
    Args:
        paper_info: Paper metadata including pdf_url
    
    Returns:
        Filepath of downloaded paper
    """
    try:
        # Use default download directory (uploads folder)
        download_dir = Path(__file__).parent.parent / "paperly" / "uploads"
        download_dir.mkdir(exist_ok=True)
        
        filepath = paper_downloader.download_paper(
            request.paper_info,
            download_dir=str(download_dir)
        )
        
        if filepath:
            return {
                "success": True,
                "message": "Paper downloaded successfully",
                "filepath": filepath,
                "filename": os.path.basename(filepath)
            }
        else:
            raise HTTPException(status_code=400, detail="Failed to download paper")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Download failed: {str(e)}")


@router.post("/analyze")
async def analyze_paper(file: UploadFile = File(...)):
    """
    Analyze an uploaded PDF research paper
    
    Args:
        file: PDF file upload
    
    Returns:
        Analysis results including domain, concepts, technologies, etc.
    """
    try:
        # Validate file type
        if not file.filename.lower().endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are accepted")
        
        # Create temp directory for uploads
        temp_dir = Path(__file__).parent.parent / "paperly" / "uploads"
        temp_dir.mkdir(exist_ok=True)
        
        # Save uploaded file
        file_path = temp_dir / file.filename
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Extract text from PDF
        text = pdf_processor.extract_text(str(file_path))
        
        if not text or len(text.strip()) < 100:
            raise HTTPException(status_code=400, detail="Could not extract sufficient text from PDF")
        
        # Analyze with NLP
        analysis = nlp_analyzer.analyze_research_paper(text)
        
        # Generate project plan (optional)
        # project_plan = project_planner.generate_plan(analysis)
        
        return {
            "success": True,
            "message": "Paper analyzed successfully",
            "filename": file.filename,
            "analysis": analysis,
            # "project_plan": project_plan
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.post("/analyze_path")
async def analyze_paper_path(request: AnalyzePathRequest):
    """
    Analyze a PDF paper from a file path
    
    Args:
        filepath: Path to PDF file
    
    Returns:
        Analysis results
    """
    try:
        filepath = request.filepath
        
        # Validate file exists
        if not os.path.exists(filepath):
            raise HTTPException(status_code=404, detail="File not found")
        
        if not filepath.lower().endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are supported")
        
        # Extract text from PDF
        text = pdf_processor.extract_text(filepath)
        
        if not text or len(text.strip()) < 100:
            raise HTTPException(status_code=400, detail="Could not extract sufficient text from PDF")
        
        # Analyze with NLP
        analysis = nlp_analyzer.analyze_research_paper(text)
        
        return {
            "success": True,
            "message": "Paper analyzed successfully",
            "filepath": filepath,
            "analysis": analysis
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.post("/compare")
async def compare_papers(request: CompareRequest):
    """
    Compare multiple analyzed papers
    
    Args:
        papers: List of paper analysis objects
    
    Returns:
        Comparison results with recommendations
    """
    try:
        if len(request.papers) < 2:
            raise HTTPException(status_code=400, detail="At least 2 papers required for comparison")
        
        # Compare papers
        comparison = paper_comparator.compare_papers(request.papers)
        
        return {
            "success": True,
            "message": "Papers compared successfully",
            "paper_count": len(request.papers),
            "comparison": comparison
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Comparison failed: {str(e)}")


@router.post("/compare_multiple")
async def compare_multiple_papers(files: List[UploadFile] = File(...)):
    """
    Upload multiple papers and compare them directly
    
    Args:
        files: List of PDF files to compare (minimum 2)
        
    Returns:
        Comparison results with analyzed papers
    """
    try:
        if len(files) < 2:
            raise HTTPException(
                status_code=400, 
                detail="At least 2 PDF files required for comparison"
            )
        
        # Validate all files are PDFs
        for file in files:
            if not file.filename.lower().endswith('.pdf'):
                raise HTTPException(
                    status_code=400,
                    detail=f"File {file.filename} is not a PDF"
                )
        
        analyzed_papers = []
        
        # Process each file
        for file in files:
            try:
                # Save file temporarily
                uploads_dir = Path(__file__).parent.parent / "paperly" / "uploads"
                uploads_dir.mkdir(exist_ok=True)
                
                file_path = uploads_dir / file.filename
                
                # Save uploaded file
                with open(file_path, "wb") as f:
                    content = await file.read()
                    f.write(content)
                
                # Extract text
                text = pdf_processor.extract_text(str(file_path))
                
                if not text or len(text.strip()) < 100:
                    raise Exception(f"Could not extract sufficient text from {file.filename}")
                
                # Analyze
                analysis = nlp_analyzer.analyze_research_paper(text)
                
                # Add to analyzed papers list
                analyzed_papers.append({
                    'filename': file.filename,
                    'filepath': str(file_path),
                    'analysis': analysis
                })
                
            except Exception as e:
                # If one file fails, continue with others
                print(f"Error analyzing {file.filename}: {str(e)}")
                # Still add to list with error
                analyzed_papers.append({
                    'filename': file.filename,
                    'error': str(e)
                })
        
        # Filter out papers with errors
        valid_papers = [p for p in analyzed_papers if 'analysis' in p]
        
        if len(valid_papers) < 2:
            raise HTTPException(
                status_code=400,
                detail=f"Successfully analyzed only {len(valid_papers)} papers. Need at least 2."
            )
        
        # Compare the papers
        comparison = paper_comparator.compare_papers(valid_papers)
        
        return {
            "success": True,
            "message": f"Successfully compared {len(valid_papers)} papers",
            "papers": valid_papers,
            "comparison": comparison,
            "total_uploaded": len(files),
            "successfully_analyzed": len(valid_papers)
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Comparison failed: {str(e)}"
        )


@router.get("/stats")
async def get_statistics():
    """
    Get statistics about analyzed papers
    
    Returns:
        Statistics including total papers, domains, etc.
    """
    try:
        uploads_dir = Path(__file__).parent.parent / "paperly" / "uploads"
        reports_dir = Path(__file__).parent.parent / "paperly" / "reports"
        
        pdf_count = len(list(uploads_dir.glob("*.pdf"))) if uploads_dir.exists() else 0
        report_count = len(list(reports_dir.glob("*.txt"))) if reports_dir.exists() else 0
        
        return {
            "success": True,
            "statistics": {
                "total_pdfs": pdf_count,
                "total_reports": report_count,
                "uploads_directory": str(uploads_dir),
                "reports_directory": str(reports_dir)
            }
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get statistics: {str(e)}")
