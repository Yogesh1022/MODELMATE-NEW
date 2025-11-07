#!/usr/bin/env python3
"""
Lightweight Research Paper Analyzer - Terminal Version
Uses free NLP libraries without API keys
Includes R-Agent integration and paper comparison
"""

import os
import sys
from pathlib import Path
from datetime import datetime
import requests
from tkinter import Tk, filedialog
from pdf_processor import PDFProcessor
from nlp_analyzer import LightweightNLPAnalyzer
from simple_project_planner import SimpleProjectPlanner
from paper_downloader import PaperDownloader
from paper_comparator import PaperComparator


class TerminalResearchAnalyzer:
    """Terminal-based research paper analyzer with R-Agent integration"""
    
    def __init__(self):
        self.pdf_processor = PDFProcessor()
        self.nlp_analyzer = LightweightNLPAnalyzer()
        self.project_planner = SimpleProjectPlanner()
        self.paper_downloader = PaperDownloader()
        self.paper_comparator = PaperComparator()
        self.analyzed_papers = []  # Store analyzed papers for comparison
        self.download_directory = None  # User's custom PC download directory (required)
        self.ensure_directories()
        self.setup_download_directory()  # Ask for directory at startup
    
    def ensure_directories(self):
        """Create necessary directories"""
        for directory in ['uploads', 'outputs', 'reports']:
            Path(directory).mkdir(exist_ok=True)
    
    def setup_download_directory(self):
        """Setup custom download directory for papers (required at startup)"""
        print("\n📁 DOWNLOAD DIRECTORY SETUP")
        print("="*70)
        print("Papers will be downloaded to your PC directory.")
        print("The 'uploads' folder is only for viewing past analysis history.")
        print("="*70)
        
        while not self.download_directory:
            print("\nChoose download directory:")
            print("1. Browse and select folder (recommended)")
            print("2. Enter path manually")
            print("3. Use default (Downloads/ResearchPapers)")
            
            choice = input("\nSelect option (1-3): ").strip()
            
            if choice == "1":
                # Open file browser dialog
                print("\n📂 Opening folder browser...")
                print("(A window will open - select or create a folder)")
                
                # Hide the root tkinter window
                root = Tk()
                root.withdraw()
                root.attributes('-topmost', True)
                
                custom_dir = filedialog.askdirectory(
                    title="Select folder to save downloaded papers",
                    mustexist=False
                )
                root.destroy()
                
                if custom_dir:
                    # Create directory if it doesn't exist
                    try:
                        os.makedirs(custom_dir, exist_ok=True)
                        self.download_directory = custom_dir
                        print(f"\n✓ Papers will be downloaded to: {self.download_directory}")
                    except Exception as e:
                        print(f"\n❌ Failed to create directory: {e}")
                        print("Please try again.")
                else:
                    print("\n❌ No folder selected. Please try again.")
            
            elif choice == "2":
                # Manual entry
                print("\nEnter the full directory path:")
                print("Example: C:\\Users\\YourName\\Documents\\ResearchPapers")
                custom_dir = input("\nDirectory path: ").strip()
                
                if custom_dir:
                    try:
                        os.makedirs(custom_dir, exist_ok=True)
                        self.download_directory = custom_dir
                        print(f"\n✓ Papers will be downloaded to: {self.download_directory}")
                    except Exception as e:
                        print(f"\n❌ Failed to create directory: {e}")
                        print("Please try again.")
                else:
                    print("\n❌ Empty path. Please try again.")
            
            elif choice == "3":
                # Use default
                user_home = os.path.expanduser("~")
                custom_dir = os.path.join(user_home, "Downloads", "ResearchPapers")
                
                try:
                    os.makedirs(custom_dir, exist_ok=True)
                    self.download_directory = custom_dir
                    print(f"\n✓ Papers will be downloaded to: {self.download_directory}")
                except Exception as e:
                    print(f"\n❌ Failed to create directory: {e}")
                    print("Please try again.")
            
            else:
                print("\n❌ Invalid option. Please choose 1, 2, or 3.")
    
    def print_header(self):
        """Print application header"""
        print("\n" + "="*70)
        print("  🧠 RESEARCH PAPER ANALYZER - Terminal Edition")
        print("  Lightweight NLP Analysis without API Keys")
        print("  🔬 R-Agent Integration | 📊 Paper Comparison")
        print("="*70 + "\n")
    
    def print_separator(self, char="-", length=70):
        """Print separator line"""
        print(char * length)
    
    def search_paper(self):
        """Search for research paper file or download using R-Agent"""
        print("📄 PAPER OPTIONS")
        self.print_separator()
        print("\nOptions:")
        print("1. Download paper using R-Agent (saves to your PC directory)")
        print("2. Enter PDF file path manually")
        print("3. Choose from your PC download folder")
        print("4. View past analysis history (uploads folder)")
        print("5. Compare analyzed papers")
        print("6. Exit")
        
        choice = input("\nSelect option (1-6): ").strip()
        
        if choice == "1":
            return self.download_paper_workflow()
        
        elif choice == "2":
            file_path = input("\nEnter PDF file path: ").strip()
            if os.path.exists(file_path) and file_path.lower().endswith('.pdf'):
                return file_path
            else:
                print("❌ Invalid PDF file path!")
                return None
        
        elif choice == "3":
            # Choose from PC download directory
            download_dir = Path(self.download_directory)
            pdf_files = list(download_dir.glob("*.pdf"))
            
            if not pdf_files:
                print(f"\n❌ No PDF files found in {self.download_directory}")
                print("Please download papers first using option 1.")
                return None
            
            print(f"\n📁 Papers in your PC directory ({len(pdf_files)} files):")
            for i, pdf_file in enumerate(pdf_files, 1):
                file_size = pdf_file.stat().st_size / 1024  # KB
                print(f"{i}. {pdf_file.name} ({file_size:.1f} KB)")
            
            try:
                file_choice = int(input(f"\nSelect file (1-{len(pdf_files)}): "))
                if 1 <= file_choice <= len(pdf_files):
                    return str(pdf_files[file_choice - 1])
                else:
                    print("❌ Invalid selection!")
                    return None
            except ValueError:
                print("❌ Invalid input!")
                return None
        
        elif choice == "4":
            # View past history from uploads folder
            uploads_dir = Path("uploads")
            pdf_files = list(uploads_dir.glob("*.pdf"))
            
            if not pdf_files:
                print("\n❌ No past analysis history found in uploads folder!")
                return None
            
            print(f"\n� Past Analysis History ({len(pdf_files)} files):")
            print("(These are old papers from previous sessions)")
            for i, pdf_file in enumerate(pdf_files, 1):
                file_size = pdf_file.stat().st_size / 1024  # KB
                print(f"{i}. {pdf_file.name} ({file_size:.1f} KB)")
            
            try:
                file_choice = int(input(f"\nSelect file (1-{len(pdf_files)}): "))
                if 1 <= file_choice <= len(pdf_files):
                    return str(pdf_files[file_choice - 1])
                else:
                    print("❌ Invalid selection!")
                    return None
            except ValueError:
                print("❌ Invalid input!")
                return None
        
        elif choice == "5":
            if len(self.analyzed_papers) < 2:
                print(f"\n❌ Need at least 2 analyzed papers to compare!")
                print(f"   Currently have: {len(self.analyzed_papers)} paper(s)")
                print("   Analyze more papers first.")
                return "COMPARE_INSUFFICIENT"
            return "COMPARE"
        
        elif choice == "6":
            return "EXIT"
        
        else:
            print("❌ Invalid option!")
            return None
    
    def download_paper_workflow(self):
        """Download paper using R-Agent"""
        print("\n🔬 R-AGENT: Paper Download")
        self.print_separator()
        print(f"📁 Save location: {self.download_directory}")
        
        query = input("\nEnter research topic to search (e.g., 'deep learning NLP'): ").strip()
        
        if not query:
            print("❌ Empty query!")
            return None
        
        print(f"\n⏳ Searching arXiv for papers on '{query}'...")
        papers = self.paper_downloader.search_arxiv(query, limit=5)
        
        if not papers:
            print("❌ No papers found!")
            return None
        
        # Display results
        print("\n📚 Search Results:")
        self.print_separator()
        for i, paper in enumerate(papers, 1):
            print(f"\n{i}. 📄 {paper['title'][:70]}...")
            print(f"   👨‍🔬 Authors: {', '.join(paper['authors'][:3])}{'...' if len(paper['authors']) > 3 else ''}")
            print(f"   📅 Year: {paper['year']}")
            print(f"   🧠 Abstract: {paper['abstract'][:150]}...")
        
        # Select paper
        try:
            selection = int(input(f"\nSelect paper to download (1-{len(papers)}) or 0 to cancel: "))
            
            if selection == 0:
                return None
            
            if 1 <= selection <= len(papers):
                selected_paper = papers[selection - 1]
                print(f"\n⏳ Downloading: {selected_paper['title'][:50]}...")
                
                # Pass custom download directory to downloader
                file_path = self.paper_downloader.download_paper(
                    selected_paper, 
                    download_dir=self.download_directory
                )
                
                if file_path:
                    print(f"✓ Downloaded to: {file_path}")
                    return file_path
                else:
                    print("❌ Download failed!")
                    return None
            else:
                print("❌ Invalid selection!")
                return None
                
        except ValueError:
            print("❌ Invalid input!")
            return None
    
    def analyze_paper(self, file_path):
        """Analyze research paper and generate project plan"""
        print(f"\n📖 Analyzing: {Path(file_path).name}")
        self.print_separator()
        
        # Step 1: Extract text
        print("\n[1/4] 📄 Extracting text from PDF...")
        extracted_text = self.pdf_processor.extract_text(file_path)
        
        if not extracted_text or len(extracted_text.strip()) < 100:
            print("❌ Failed to extract text from PDF!")
            return None
        
        print(f"✓ Extracted {len(extracted_text)} characters")
        
        # Step 2: Analyze with NLP
        print("\n[2/4] 🧠 Analyzing paper with NLP (this may take a minute)...")
        paper_analysis = self.nlp_analyzer.analyze_research_paper(extracted_text)
        print("✓ Analysis complete")
        
        # Step 3: Generate project plan
        print("\n[3/4] 📋 Generating project implementation plan...")
        project_plan = self.project_planner.generate_plan(paper_analysis)
        print("✓ Project plan generated")
        
        # Step 4: Save results
        print("\n[4/4] 💾 Saving results...")
        report_path = self.save_report(paper_analysis, project_plan, Path(file_path).stem)
        print(f"✓ Report saved to: {report_path}")
        
        # Store for comparison
        self.analyzed_papers.append({
            'file_path': file_path,
            'filename': Path(file_path).name,
            'analysis': paper_analysis,
            'project_plan': project_plan,
            'analyzed_at': datetime.now()
        })
        
        return paper_analysis, project_plan
    
    def display_analysis(self, paper_analysis, project_plan):
        """Display analysis results in terminal"""
        print("\n\n" + "="*70)
        print("  📊 ANALYSIS RESULTS")
        print("="*70)
        
        # Paper Overview
        print("\n📑 PAPER OVERVIEW")
        self.print_separator()
        print(f"Title:      {paper_analysis.get('title', 'N/A')}")
        print(f"Domain:     {paper_analysis.get('domain', 'N/A')}")
        print(f"Complexity: {paper_analysis.get('complexity', 'N/A')}")
        
        # Summary
        summary = paper_analysis.get('summary', '')
        if summary:
            print(f"\n📝 BRIEF SUMMARY")
            self.print_separator()
            print(self.wrap_text(summary, 70))
        
        # Key Concepts
        key_concepts = paper_analysis.get('key_concepts', [])
        if key_concepts:
            print(f"\n🔑 KEY CONCEPTS")
            self.print_separator()
            for i, concept in enumerate(key_concepts[:10], 1):
                print(f"{i:2d}. {concept}")
        
        # Technologies
        technologies = paper_analysis.get('technologies', [])
        if technologies:
            print(f"\n⚙️ TECHNOLOGIES & TOOLS")
            self.print_separator()
            for tech in technologies[:10]:
                print(f"  • {tech}")
        
        # Applications
        applications = paper_analysis.get('applications', [])
        if applications:
            print(f"\n💡 POTENTIAL APPLICATIONS")
            self.print_separator()
            for app in applications[:5]:
                print(f"  • {app}")
        
        # Project Plan
        print(f"\n\n" + "="*70)
        print("  📋 PROJECT IMPLEMENTATION PLAN")
        print("="*70)
        
        # Project Overview
        overview = project_plan.get('overview', {})
        print(f"\n📊 PROJECT OVERVIEW")
        self.print_separator()
        print(f"Duration:   {overview.get('duration', 'N/A')}")
        print(f"Complexity: {overview.get('complexity', 'N/A')}")
        print(f"Team Size:  {overview.get('team_size', 'N/A')}")
        
        # Implementation Phases
        phases = project_plan.get('phases', [])
        if phases:
            print(f"\n🗺️ IMPLEMENTATION PHASES ({len(phases)} phases)")
            self.print_separator()
            for i, phase in enumerate(phases, 1):
                print(f"\nPhase {i}: {phase.get('name', 'N/A')}")
                print(f"  Duration: {phase.get('duration', 'N/A')}")
                print(f"  Goal:     {phase.get('goal', 'N/A')}")
                
                tasks = phase.get('tasks', [])
                if tasks:
                    print(f"  Tasks:")
                    for task in tasks[:3]:
                        print(f"    • {task}")
                    if len(tasks) > 3:
                        print(f"    ... and {len(tasks) - 3} more")
        
        # Tech Stack
        tech_stack = project_plan.get('tech_stack', [])
        if tech_stack:
            print(f"\n🛠️ RECOMMENDED TECH STACK")
            self.print_separator()
            for tech in tech_stack[:10]:
                print(f"  • {tech}")
        
        # Quick Start Guide
        quick_start = project_plan.get('quick_start', [])
        if quick_start:
            print(f"\n🚀 QUICK START GUIDE")
            self.print_separator()
            for i, step in enumerate(quick_start, 1):
                print(f"{i}. {step}")
        
        print("\n" + "="*70 + "\n")
    
    def wrap_text(self, text, width):
        """Wrap text to specified width"""
        words = text.split()
        lines = []
        current_line = []
        current_length = 0
        
        for word in words:
            if current_length + len(word) + 1 <= width:
                current_line.append(word)
                current_length += len(word) + 1
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
                current_length = len(word)
        
        if current_line:
            lines.append(' '.join(current_line))
        
        return '\n'.join(lines)
    
    def save_report(self, paper_analysis, project_plan, filename):
        """Save analysis report to file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_filename = f"reports/{filename}_report_{timestamp}.txt"
        
        with open(report_filename, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("  RESEARCH PAPER ANALYSIS REPORT\n")
            f.write("  Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")
            f.write("="*70 + "\n\n")
            
            # Paper Overview
            f.write("PAPER OVERVIEW\n")
            f.write("-"*70 + "\n")
            f.write(f"Title:      {paper_analysis.get('title', 'N/A')}\n")
            f.write(f"Domain:     {paper_analysis.get('domain', 'N/A')}\n")
            f.write(f"Complexity: {paper_analysis.get('complexity', 'N/A')}\n\n")
            
            # Summary
            summary = paper_analysis.get('summary', '')
            if summary:
                f.write("BRIEF SUMMARY\n")
                f.write("-"*70 + "\n")
                f.write(summary + "\n\n")
            
            # Key Concepts
            key_concepts = paper_analysis.get('key_concepts', [])
            if key_concepts:
                f.write("KEY CONCEPTS\n")
                f.write("-"*70 + "\n")
                for i, concept in enumerate(key_concepts, 1):
                    f.write(f"{i}. {concept}\n")
                f.write("\n")
            
            # Technologies
            technologies = paper_analysis.get('technologies', [])
            if technologies:
                f.write("TECHNOLOGIES & TOOLS\n")
                f.write("-"*70 + "\n")
                for tech in technologies:
                    f.write(f"  • {tech}\n")
                f.write("\n")
            
            # Applications
            applications = paper_analysis.get('applications', [])
            if applications:
                f.write("POTENTIAL APPLICATIONS\n")
                f.write("-"*70 + "\n")
                for app in applications:
                    f.write(f"  • {app}\n")
                f.write("\n")
            
            # Project Plan
            f.write("\n" + "="*70 + "\n")
            f.write("  PROJECT IMPLEMENTATION PLAN\n")
            f.write("="*70 + "\n\n")
            
            overview = project_plan.get('overview', {})
            f.write("PROJECT OVERVIEW\n")
            f.write("-"*70 + "\n")
            f.write(f"Duration:   {overview.get('duration', 'N/A')}\n")
            f.write(f"Complexity: {overview.get('complexity', 'N/A')}\n")
            f.write(f"Team Size:  {overview.get('team_size', 'N/A')}\n\n")
            
            # Phases
            phases = project_plan.get('phases', [])
            if phases:
                f.write("IMPLEMENTATION PHASES\n")
                f.write("-"*70 + "\n")
                for i, phase in enumerate(phases, 1):
                    f.write(f"\nPhase {i}: {phase.get('name', 'N/A')}\n")
                    f.write(f"Duration: {phase.get('duration', 'N/A')}\n")
                    f.write(f"Goal:     {phase.get('goal', 'N/A')}\n")
                    
                    tasks = phase.get('tasks', [])
                    if tasks:
                        f.write("Tasks:\n")
                        for task in tasks:
                            f.write(f"  • {task}\n")
                f.write("\n")
            
            # Tech Stack
            tech_stack = project_plan.get('tech_stack', [])
            if tech_stack:
                f.write("RECOMMENDED TECH STACK\n")
                f.write("-"*70 + "\n")
                for tech in tech_stack:
                    f.write(f"  • {tech}\n")
                f.write("\n")
            
            # Quick Start
            quick_start = project_plan.get('quick_start', [])
            if quick_start:
                f.write("QUICK START GUIDE\n")
                f.write("-"*70 + "\n")
                for i, step in enumerate(quick_start, 1):
                    f.write(f"{i}. {step}\n")
                f.write("\n")
        
        return report_filename
    
    def compare_papers(self):
        """Compare multiple analyzed papers"""
        print("\n\n" + "="*70)
        print("  📊 PAPER COMPARISON")
        print("="*70)
        
        # Simplified comparison menu
        print("\n🔍 What would you like to do?")
        print("\n1. Compare papers I've already analyzed (this session)")
        print("   → Fast comparison of papers you just analyzed")
        print("   → Need at least 2 analyzed papers")
        
        print("\n2. Analyze & compare papers from my download folder")
        print("   → Pick papers from your PC download folder")
        print("   → System will analyze them first, then compare")
        
        print("\n3. Analyze & compare papers from history (uploads folder)")
        print("   → Pick old papers from previous sessions")
        print("   → System will analyze them first, then compare")
        
        print("\n4. Cancel")
        
        source_choice = input("\nSelect option (1-4): ").strip()
        
        if source_choice == "4":
            return
        
        if source_choice == "1":
            # Compare already analyzed papers from current session
            if len(self.analyzed_papers) < 2:
                print(f"\n❌ Need at least 2 analyzed papers!")
                print(f"   Currently have: {len(self.analyzed_papers)} paper(s)")
                print("\n💡 Tip: Use option 2 or 3 to analyze and compare papers")
                return
            
            # Show analyzed papers
            print(f"\n📚 Analyzed Papers in This Session ({len(self.analyzed_papers)} total):")
            self.print_separator()
            for i, paper in enumerate(self.analyzed_papers, 1):
                print(f"{i}. {paper['filename']}")
                print(f"   Domain: {paper['analysis'].get('domain', 'N/A')}")
                print(f"   Complexity: {paper['analysis'].get('complexity', 'N/A')}")
                print(f"   Analyzed: {paper['analyzed_at'].strftime('%H:%M:%S')}")
            
            # Select papers to compare
            print("\nSelect papers to compare:")
            print("Enter paper numbers separated by commas (e.g., 1,2,3)")
            print("Or press Enter to compare ALL papers")
            
            selection = input("\nYour selection: ").strip()
            
            if not selection:
                # Compare all papers
                papers_to_compare = self.analyzed_papers
            else:
                try:
                    indices = [int(x.strip()) - 1 for x in selection.split(',')]
                    if all(0 <= i < len(self.analyzed_papers) for i in indices):
                        if len(indices) < 2:
                            print("❌ Need at least 2 papers to compare!")
                            return
                        papers_to_compare = [self.analyzed_papers[i] for i in indices]
                    else:
                        print("❌ Invalid paper numbers!")
                        return
                except ValueError:
                    print("❌ Invalid input format!")
                    return
        
        elif source_choice == "2":
            # Analyze papers from PC download directory
            download_dir = Path(self.download_directory)
            all_pdf_files = list(download_dir.glob("*.pdf"))
            
            if not all_pdf_files:
                print(f"\n❌ No PDF files found in {self.download_directory}")
                print("\n💡 Tip: Download papers first using R-Agent (option 1 in main menu)")
                return
            
            print(f"\n📚 Papers in Your Download Folder ({len(all_pdf_files)} total):")
            print(f"📁 Location: {self.download_directory}")
            self.print_separator()
            for i, pdf_file in enumerate(all_pdf_files, 1):
                file_size = pdf_file.stat().st_size / 1024  # KB
                print(f"{i}. {pdf_file.name} ({file_size:.1f} KB)")
            
            print("\n📝 Select papers to analyze and compare:")
            print("Enter paper numbers separated by commas (e.g., 1,2,3)")
            print("⚠️  Need at least 2 papers")
            
            selection = input("\nYour selection: ").strip()
            
            try:
                indices = [int(x.strip()) - 1 for x in selection.split(',')]
                if all(0 <= i < len(all_pdf_files) for i in indices):
                    if len(indices) < 2:
                        print("❌ Need at least 2 papers to compare!")
                        return
                    
                    # Analyze selected papers
                    print(f"\n🔄 Analyzing {len(indices)} papers...")
                    papers_to_compare = []
                    for idx, i in enumerate(indices, 1):
                        file_path = str(all_pdf_files[i])
                        print(f"\n[{idx}/{len(indices)}] Analyzing: {all_pdf_files[i].name}")
                        result = self.analyze_paper(file_path)
                        if result:
                            papers_to_compare.append(self.analyzed_papers[-1])
                    
                    if len(papers_to_compare) < 2:
                        print("\n❌ Failed to analyze enough papers for comparison!")
                        return
                    
                else:
                    print("❌ Invalid paper numbers!")
                    return
            except ValueError:
                print("❌ Invalid input format! Use commas to separate numbers (e.g., 1,2,3)")
                return
        
        elif source_choice == "3":
            # Analyze papers from uploads folder (history)
            uploads_dir = Path("uploads")
            all_pdf_files = list(uploads_dir.glob("*.pdf"))
            
            if not all_pdf_files:
                print("\n❌ No PDF files found in uploads folder (history is empty)")
                return
            
            print(f"\n📚 Papers in History Folder ({len(all_pdf_files)} total):")
            print(f"📁 Location: uploads/")
            self.print_separator()
            for i, pdf_file in enumerate(all_pdf_files, 1):
                file_size = pdf_file.stat().st_size / 1024  # KB
                print(f"{i}. {pdf_file.name} ({file_size:.1f} KB)")
            
            print("\n📝 Select papers to analyze and compare:")
            print("Enter paper numbers separated by commas (e.g., 1,2,3)")
            print("⚠️  Need at least 2 papers")
            
            selection = input("\nYour selection: ").strip()
            
            try:
                indices = [int(x.strip()) - 1 for x in selection.split(',')]
                if all(0 <= i < len(all_pdf_files) for i in indices):
                    if len(indices) < 2:
                        print("❌ Need at least 2 papers to compare!")
                        return
                    
                    # Analyze selected papers
                    print(f"\n🔄 Analyzing {len(indices)} papers...")
                    papers_to_compare = []
                    for idx, i in enumerate(indices, 1):
                        file_path = str(all_pdf_files[i])
                        print(f"\n[{idx}/{len(indices)}] Analyzing: {all_pdf_files[i].name}")
                        result = self.analyze_paper(file_path)
                        if result:
                            papers_to_compare.append(self.analyzed_papers[-1])
                    
                    if len(papers_to_compare) < 2:
                        print("\n❌ Failed to analyze enough papers for comparison!")
                        return
                    
                else:
                    print("❌ Invalid paper numbers!")
                    return
            except ValueError:
                print("❌ Invalid input format! Use commas to separate numbers (e.g., 1,2,3)")
                return
        
        else:
            print("❌ Invalid option!")
            return
        
        # Perform comparison
        print(f"\n⏳ Comparing {len(papers_to_compare)} papers...")
        comparison = self.paper_comparator.compare_papers(papers_to_compare)
        
        # Display comparison results
        self.display_comparison(comparison, papers_to_compare)
        
        # Save comparison report
        self.save_comparison_report(comparison, papers_to_compare)
    
    def display_comparison(self, comparison, papers):
        """Display comparison results"""
        print("\n\n" + "="*70)
        print("  📊 COMPARISON RESULTS")
        print("="*70)
        
        # Overview table
        print("\n📋 PAPERS OVERVIEW")
        self.print_separator()
        print(f"{'No.':<5} {'Title':<40} {'Domain':<20} {'Complexity':<15}")
        self.print_separator()
        for i, paper in enumerate(papers, 1):
            title = paper['analysis'].get('title', 'N/A')[:38]
            domain = paper['analysis'].get('domain', 'N/A')[:18]
            complexity = paper['analysis'].get('complexity', 'N/A')
            print(f"{i:<5} {title:<40} {domain:<20} {complexity:<15}")
        
        # Complexity comparison
        print("\n📊 COMPLEXITY COMPARISON")
        self.print_separator()
        for score in comparison['complexity_scores']:
            print(f"{score['paper_num']}. {score['filename'][:50]}")
            print(f"   Complexity: {score['complexity']} | Score: {score['score']}/10")
        
        # Domain comparison
        print("\n🔬 DOMAIN ANALYSIS")
        self.print_separator()
        domains = {}
        for paper in papers:
            domain = paper['analysis'].get('domain', 'Unknown')
            domains[domain] = domains.get(domain, 0) + 1
        for domain, count in domains.items():
            print(f"  {domain}: {count} paper(s)")
        
        # Technology overlap
        print("\n⚙️ TECHNOLOGY OVERLAP")
        self.print_separator()
        tech_overlap = comparison.get('technology_overlap', [])
        if tech_overlap:
            for tech, count in tech_overlap[:10]:
                bar = "█" * min(count * 2, 20)
                print(f"  {tech:<25} {bar} ({count} papers)")
        else:
            print("  No common technologies found")
        
        # Concept overlap
        print("\n💡 CONCEPT OVERLAP")
        self.print_separator()
        concept_overlap = comparison.get('concept_overlap', [])
        if concept_overlap:
            for concept, count in concept_overlap[:10]:
                bar = "█" * min(count * 2, 20)
                print(f"  {concept:<25} {bar} ({count} papers)")
        else:
            print("  No common concepts found")
        
        # Recommendation
        print("\n🏆 RECOMMENDATION")
        self.print_separator()
        recommendation = comparison.get('recommendation', {})
        
        print(f"\n✨ BEST PAPER FOR IMPLEMENTATION:")
        best = recommendation.get('best_paper', {})
        print(f"   📄 {best.get('filename', 'N/A')}")
        print(f"   📊 Overall Score: {best.get('score', 0)}/10")
        print(f"\n🎯 REASONS:")
        for reason in recommendation.get('reasons', []):
            print(f"   • {reason}")
        
        if recommendation.get('runner_up'):
            print(f"\n🥈 RUNNER-UP:")
            runner = recommendation.get('runner_up', {})
            print(f"   📄 {runner.get('filename', 'N/A')}")
            print(f"   📊 Score: {runner.get('score', 0)}/10")
        
        # Conclusion
        print("\n📝 CONCLUSION")
        self.print_separator()
        conclusion = comparison.get('conclusion', '')
        print(self.wrap_text(conclusion, 70))
        
        print("\n" + "="*70 + "\n")
    
    def save_comparison_report(self, comparison, papers):
        """Save comparison report to file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_filename = f"reports/comparison_report_{timestamp}.txt"
        
        with open(report_filename, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("  PAPER COMPARISON REPORT\n")
            f.write("  Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")
            f.write("="*70 + "\n\n")
            
            f.write(f"COMPARING {len(papers)} PAPERS\n")
            f.write("-"*70 + "\n")
            for i, paper in enumerate(papers, 1):
                f.write(f"{i}. {paper['filename']}\n")
                f.write(f"   Domain: {paper['analysis'].get('domain', 'N/A')}\n")
                f.write(f"   Complexity: {paper['analysis'].get('complexity', 'N/A')}\n\n")
            
            f.write("\nCOMPLEXITY COMPARISON\n")
            f.write("-"*70 + "\n")
            for score in comparison['complexity_scores']:
                f.write(f"{score['paper_num']}. {score['filename']}\n")
                f.write(f"   Complexity: {score['complexity']} | Score: {score['score']}/10\n\n")
            
            f.write("\nTECHNOLOGY OVERLAP\n")
            f.write("-"*70 + "\n")
            for tech, count in comparison.get('technology_overlap', [])[:15]:
                f.write(f"  {tech}: {count} papers\n")
            
            f.write("\n\nCONCEPT OVERLAP\n")
            f.write("-"*70 + "\n")
            for concept, count in comparison.get('concept_overlap', [])[:15]:
                f.write(f"  {concept}: {count} papers\n")
            
            f.write("\n\nRECOMMENDATION\n")
            f.write("-"*70 + "\n")
            recommendation = comparison.get('recommendation', {})
            best = recommendation.get('best_paper', {})
            f.write(f"\nBEST PAPER: {best.get('filename', 'N/A')}\n")
            f.write(f"Score: {best.get('score', 0)}/10\n\n")
            f.write("REASONS:\n")
            for reason in recommendation.get('reasons', []):
                f.write(f"  • {reason}\n")
            
            f.write("\n\nCONCLUSION\n")
            f.write("-"*70 + "\n")
            f.write(comparison.get('conclusion', '') + "\n")
        
        print(f"\n💾 Comparison report saved to: {report_filename}")
    
    def run(self):
        """Main application loop"""
        self.print_header()
        
        while True:
            file_path = self.search_paper()
            
            if file_path == "EXIT":
                print("\n👋 Goodbye!")
                break
            
            if file_path == "COMPARE":
                self.compare_papers()
                continue
            
            if file_path == "COMPARE_INSUFFICIENT":
                retry = input("\nContinue analyzing papers? (y/n): ").strip().lower()
                if retry != 'y':
                    break
                continue
            
            if not file_path:
                retry = input("\nTry again? (y/n): ").strip().lower()
                if retry != 'y':
                    break
                continue
            
            # Analyze paper
            result = self.analyze_paper(file_path)
            
            if result:
                paper_analysis, project_plan = result
                self.display_analysis(paper_analysis, project_plan)
                
                # Show paper count
                print(f"\n📚 Total analyzed papers in session: {len(self.analyzed_papers)}")
                print(f"📁 Downloaded to: {self.download_directory}")
                if len(self.analyzed_papers) >= 2:
                    print("   💡 Tip: You can now compare papers (option 5)")
            
            # Ask to analyze another
            print("\nWhat would you like to do next?")
            print("1. Analyze another paper")
            print("2. Compare analyzed papers")
            print("3. Exit")
            
            next_choice = input("\nSelect option (1-3): ").strip()
            
            if next_choice == "2":
                self.compare_papers()
            elif next_choice == "3":
                print("\n👋 Goodbye!")
                break
            elif next_choice != "1":
                print("\n👋 Goodbye!")
                break


def main():
    """Main entry point"""
    try:
        analyzer = TerminalResearchAnalyzer()
        analyzer.run()
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
