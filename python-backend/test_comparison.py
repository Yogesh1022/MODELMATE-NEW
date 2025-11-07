"""Test multi-paper comparison endpoint with sample PDFs"""
import requests
import os
from pathlib import Path

# Backend URL
BASE_URL = "http://127.0.0.1:8000"

# Get 2 PDF files to compare
uploads_dir = Path(__file__).parent / "paperly" / "uploads"
pdf_files = list(uploads_dir.glob("*.pdf"))[:2]

print(f"Found {len(pdf_files)} PDFs for testing")
print(f"Files: {[f.name for f in pdf_files]}")

if len(pdf_files) < 2:
    print("ERROR: Need at least 2 PDF files for comparison test")
    exit(1)

# Prepare files for multipart upload
files = []
for pdf_file in pdf_files:
    with open(pdf_file, 'rb') as f:
        files.append(('files', (pdf_file.name, f.read(), 'application/pdf')))

print(f"\nSending comparison request to {BASE_URL}/api/paperly/compare_multiple...")

# Make POST request
response = requests.post(
    f"{BASE_URL}/api/paperly/compare_multiple",
    files=files
)

print(f"Status Code: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    print("\n✅ SUCCESS!")
    print(f"Papers compared: {data.get('successfully_analyzed', 0)}")
    print(f"Total uploaded: {data.get('total_uploaded', 0)}")
    
    # Check if chart_data exists
    comparison = data.get('comparison', {})
    chart_data = comparison.get('chart_data')
    
    if chart_data:
        print("\n📊 Chart Data Available:")
        print(f"  - Keys: {list(chart_data.keys())}")
        
        # Check multi-dimensional comparison
        if 'multi_dimensional_comparison' in chart_data:
            multi_dim = chart_data['multi_dimensional_comparison']
            print(f"\n  Multi-Dimensional Comparison:")
            print(f"    - Papers: {multi_dim.get('paper_count', 0)}")
            print(f"    - Metrics: {len(multi_dim.get('metrics', []))}")
    else:
        print("\n❌ No chart_data in response!")
        print(f"Comparison keys: {list(comparison.keys())}")
else:
    print(f"\n❌ FAILED!")
    print(f"Response: {response.text[:500]}")
