"""
Project Cleanup Script
Removes unnecessary documentation and test files while preserving essential project files.
"""

import os
from pathlib import Path

# Define the project root
PROJECT_ROOT = Path(__file__).parent

# Files to DELETE (redundant documentation and test files)
FILES_TO_DELETE = [
    # Redundant fix documentation
    "auth_fix_final.md",
    "AUTH_SYSTEM_STATUS.md",
    "DATASET_CONNECTION_WORKFLOW.md",
    "DIAGRAM_ERROR_FIX.md",
    "DIAGRAM_IMAGE_404_FIX.md",
    "DIAGRAM_INTEGRATION_COMPLETE.md",
    "DIAGRAM_PROJECT_ID_FIX.md",
    "frontend_fix_summary.md",
    "LOGIN_FIX_SUMMARY.md",
    "MAIN_PROJECT_DIAGRAM_TEST_RESULTS.md",
    "MONGODB_DIAGRAM_CONNECTION_VERIFIED.md",
    "MONGODB_DIAGRAM_INTEGRATION.md",
    "MONGODB_INTEGRATION_SUCCESS.md",
    "MULTI_DATASET_IMPLEMENTATION_SUMMARY.md",
    "MULTI_DATASET_INTEGRATION.md",
    "PROJECT_DOMAIN_FETCH_README.md",
    "QUICK_GUIDE_VIEW_DIAGRAMS.md",
    "QUICK_SDLC_DIAGRAM_BUTTON.md",
    "QUICK_START_DATASETS.md",
    "SDLC_DIAGRAM_BUTTON_ENHANCEMENT.md",
    
    # Backup files
    "README.md.bak",
    
    # Temporary test files
    "test_signup_navigation.html",
    "implementation_summary.py",
    "setup_secure_auth.py",
    
    # Duplicate test files in python-backend root (keep only tests/ directory)
    "python-backend/test_mongodb_diagram_connection.py",
    "python-backend/test_mongodb_diagrams.py",
    "python-backend/test_main_project_direct.py",
    "python-backend/test_main_project_diagrams.py",
    "python-backend/test_main_project_auto.py",
    "python-backend/test_diagram_api_endpoint.py",
    "python-backend/test_diagram_api.py",
    
    # Test result documentation in tests directory
    "python-backend/tests/TEST_DIAGRAM_GENERATION_SUMMARY.md",
    "python-backend/tests/REAL_DIAGRAM_GENERATION_REPORT.md",
    "python-backend/tests/DIAGRAM_GENERATION_SUCCESS_ALL.md",
]

# Files to KEEP (essential documentation)
FILES_TO_KEEP = [
    "README.md",  # Updated main documentation
    "DATABASE_SETUP_GUIDE.md",  # New comprehensive database guide
    "SECURE_AUTH_DOCUMENTATION.md",  # Authentication guide
    "HOW_TO_VIEW_DIAGRAMS_FRONTEND.md",  # User guide for diagrams
    "MONGODB_NESTED_PROJECTS_FIX.md",  # Important architecture note
    "start_servers.bat",  # Useful utility script
]


def delete_file(file_path: Path) -> bool:
    """Delete a file if it exists"""
    try:
        if file_path.exists() and file_path.is_file():
            file_path.unlink()
            print(f"✅ Deleted: {file_path.relative_to(PROJECT_ROOT)}")
            return True
        else:
            print(f"⚠️  Not found: {file_path.relative_to(PROJECT_ROOT)}")
            return False
    except Exception as e:
        print(f"❌ Error deleting {file_path.relative_to(PROJECT_ROOT)}: {e}")
        return False


def main():
    """Main cleanup function"""
    print("=" * 80)
    print("ModelMate Project Cleanup")
    print("=" * 80)
    print()
    
    # Statistics
    deleted_count = 0
    not_found_count = 0
    error_count = 0
    
    print(f"📂 Project Root: {PROJECT_ROOT}")
    print(f"🗑️  Files to delete: {len(FILES_TO_DELETE)}")
    print()
    print("Starting cleanup...")
    print("-" * 80)
    
    # Delete each file
    for file_rel_path in FILES_TO_DELETE:
        file_path = PROJECT_ROOT / file_rel_path
        
        if file_path.exists():
            if delete_file(file_path):
                deleted_count += 1
            else:
                error_count += 1
        else:
            not_found_count += 1
            print(f"⚠️  Not found: {file_rel_path}")
    
    # Summary
    print()
    print("=" * 80)
    print("Cleanup Summary")
    print("=" * 80)
    print(f"✅ Files deleted: {deleted_count}")
    print(f"⚠️  Files not found: {not_found_count}")
    print(f"❌ Errors: {error_count}")
    print()
    
    # Show kept files
    print("📌 Essential files preserved:")
    print("-" * 80)
    for kept_file in FILES_TO_KEEP:
        kept_path = PROJECT_ROOT / kept_file
        if kept_path.exists():
            print(f"✓ {kept_file}")
        else:
            print(f"⚠️  Missing: {kept_file}")
    
    print()
    print("=" * 80)
    print("✅ Cleanup Complete!")
    print("=" * 80)
    print()
    print("📘 Key Documentation:")
    print("   - README.md                          (Main project documentation)")
    print("   - DATABASE_SETUP_GUIDE.md            (Complete MongoDB setup guide)")
    print("   - SECURE_AUTH_DOCUMENTATION.md       (Authentication system)")
    print("   - HOW_TO_VIEW_DIAGRAMS_FRONTEND.md   (Diagram viewing guide)")
    print()
    print("🧪 Test Files Location:")
    print("   - python-backend/tests/              (All test files)")
    print()
    print("⚠️  Next Steps:")
    print("   1. Review README.md for updated MongoDB instructions")
    print("   2. Check DATABASE_SETUP_GUIDE.md for complete database setup")
    print("   3. Test application: python-backend> uvicorn app:app --reload")
    print("   4. Verify no broken imports or missing files")
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n❌ Cleanup interrupted by user")
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
