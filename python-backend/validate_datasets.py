"""
Dataset Validation Script

Validates JSON dataset files to ensure they have the correct structure
for the diagram generation system.

Usage:
    python validate_datasets.py
    python validate_datasets.py --file path/to/dataset.json
"""

import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple


def validate_dataset_structure(file_path: Path) -> Tuple[bool, List[str], Dict]:
    """
    Validate dataset JSON file structure
    
    Returns:
        (is_valid, errors, stats)
    """
    errors = []
    stats = {
        'total_projects': 0,
        'projects_with_diagrams': 0,
        'unique_ids': set(),
        'duplicate_ids': [],
        'domains': set(),
        'subcategories': set()
    }
    
    # Check file exists
    if not file_path.exists():
        errors.append(f"File not found: {file_path}")
        return False, errors, stats
    
    # Load JSON
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        errors.append(f"Invalid JSON: {e}")
        return False, errors, stats
    except Exception as e:
        errors.append(f"Error reading file: {e}")
        return False, errors, stats
    
    # Validate root structure
    if 'metadata' not in data:
        errors.append("Missing 'metadata' key at root level")
    else:
        metadata = data['metadata']
        if 'domain' in metadata:
            stats['domains'].add(metadata['domain'])
        else:
            errors.append("Missing 'domain' in metadata")
    
    if 'projects' not in data:
        errors.append("Missing 'projects' key at root level")
        return False, errors, stats
    
    if not isinstance(data['projects'], list):
        errors.append("'projects' must be an array/list")
        return False, errors, stats
    
    # Validate each project
    projects = data['projects']
    stats['total_projects'] = len(projects)
    
    for idx, project in enumerate(projects):
        project_ref = f"projects[{idx}]"
        
        # Check required fields
        if 'id' not in project and 'project_id' not in project:
            errors.append(f"{project_ref}: Missing 'id' or 'project_id' field")
        else:
            project_id = project.get('id') or project.get('project_id')
            
            # Check for duplicate IDs
            if project_id in stats['unique_ids']:
                stats['duplicate_ids'].append(project_id)
                errors.append(f"{project_ref}: Duplicate ID '{project_id}'")
            else:
                stats['unique_ids'].add(project_id)
        
        # Check recommended fields
        if 'name' not in project:
            errors.append(f"{project_ref}: Missing 'name' field")
        
        if 'category' not in project:
            errors.append(f"{project_ref}: Missing 'category' field")
        
        if 'description' not in project:
            errors.append(f"{project_ref}: Missing 'description' field")
        
        # Check subcategory
        if 'subcategory' in project:
            stats['subcategories'].add(project['subcategory'])
        
        # Check diagrams
        if 'diagrams' in project:
            stats['projects_with_diagrams'] += 1
            diagrams = project['diagrams']
            
            if not isinstance(diagrams, dict):
                errors.append(f"{project_ref}: 'diagrams' must be an object/dict")
            else:
                # Check for common diagram types
                diagram_types = ['class', 'sequence', 'usecase', 'er', 'flowchart', 'workflow']
                for dtype in diagram_types:
                    if dtype in diagrams:
                        # Check if PlantUML code
                        code = diagrams[dtype]
                        if not isinstance(code, str):
                            errors.append(f"{project_ref}: diagrams.{dtype} must be a string")
                        elif not code.strip().startswith('@startuml'):
                            errors.append(f"{project_ref}: diagrams.{dtype} should start with @startuml")
    
    is_valid = len(errors) == 0
    return is_valid, errors, stats


def print_validation_report(file_path: Path, is_valid: bool, errors: List[str], stats: Dict):
    """Print formatted validation report"""
    
    print("\n" + "="*80)
    print(f"DATASET VALIDATION REPORT: {file_path.name}")
    print("="*80)
    
    # Status
    if is_valid:
        print("\n✅ STATUS: VALID - Dataset structure is correct")
    else:
        print("\n❌ STATUS: INVALID - Issues found")
    
    # Statistics
    print("\n📊 STATISTICS:")
    print(f"   Total Projects: {stats['total_projects']}")
    print(f"   Unique IDs: {len(stats['unique_ids'])}")
    print(f"   Projects with Diagrams: {stats['projects_with_diagrams']}")
    print(f"   Domains: {', '.join(stats['domains']) if stats['domains'] else 'None'}")
    print(f"   Subcategories: {len(stats['subcategories'])}")
    
    if stats['duplicate_ids']:
        print(f"\n⚠️  Duplicate IDs: {', '.join(stats['duplicate_ids'])}")
    
    # Errors
    if errors:
        print(f"\n❌ ERRORS ({len(errors)}):")
        for idx, error in enumerate(errors[:20], 1):  # Show first 20 errors
            print(f"   {idx}. {error}")
        
        if len(errors) > 20:
            print(f"   ... and {len(errors) - 20} more errors")
    
    print("\n" + "="*80 + "\n")


def validate_all_datasets(data_dir: Path):
    """Validate all dataset files in the data directory"""
    
    dataset_files = [
        "iot_projects_dataset.json",
        "aws_cloud_projects_dataset.json",
        "app_development_projects_dataset.json",
        "blockchain_projects_dataset.json",
        "ml_projects_dataset.json"
    ]
    
    print("\n🔍 VALIDATING ALL DATASETS")
    print("="*80)
    
    results = []
    
    for filename in dataset_files:
        file_path = data_dir / filename
        
        if not file_path.exists():
            print(f"\n⚠️  SKIPPED: {filename} (file not found)")
            continue
        
        is_valid, errors, stats = validate_dataset_structure(file_path)
        results.append({
            'filename': filename,
            'valid': is_valid,
            'errors': len(errors),
            'projects': stats['total_projects']
        })
        
        print_validation_report(file_path, is_valid, errors, stats)
    
    # Summary
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    
    total_valid = sum(1 for r in results if r['valid'])
    total_datasets = len(results)
    total_projects = sum(r['projects'] for r in results)
    
    print(f"\nDatasets Validated: {total_datasets}")
    print(f"Valid Datasets: {total_valid}")
    print(f"Invalid Datasets: {total_datasets - total_valid}")
    print(f"Total Projects: {total_projects}")
    
    print("\nDetailed Results:")
    for result in results:
        status = "✅ VALID" if result['valid'] else f"❌ INVALID ({result['errors']} errors)"
        print(f"  • {result['filename']:<50} {status:<20} {result['projects']} projects")
    
    print("\n" + "="*80 + "\n")


def main():
    """Main validation function"""
    
    # Get data directory
    script_dir = Path(__file__).parent
    data_dir = script_dir.parent / "data"
    
    # Check if specific file provided
    if len(sys.argv) > 1:
        file_arg = sys.argv[1]
        
        if file_arg in ['--file', '-f'] and len(sys.argv) > 2:
            file_path = Path(sys.argv[2])
        else:
            file_path = Path(file_arg)
        
        # Validate single file
        is_valid, errors, stats = validate_dataset_structure(file_path)
        print_validation_report(file_path, is_valid, errors, stats)
        
        sys.exit(0 if is_valid else 1)
    
    # Validate all datasets
    validate_all_datasets(data_dir)


if __name__ == "__main__":
    main()
