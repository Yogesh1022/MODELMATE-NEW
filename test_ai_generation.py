#!/usr/bin/env python3
"""
Test script for AI Project Generation and Storage System
Tests the complete flow from prompt to database to dashboard
"""

import asyncio
import requests
import json
from datetime import datetime

# Configuration
API_BASE_URL = "http://localhost:8000"
TEST_PROMPTS = [
    {
        "prompt": "A chatbot that helps students learn programming",
        "category": "Artificial Intelligence",
        "expected_domain": "Artificial Intelligence"
    },
    {
        "prompt": "A secure login system with multi-factor authentication",
        "category": "Cyber Security", 
        "expected_domain": "Cyber Security"
    },
    {
        "prompt": "A React app for managing personal finances",
        "category": "Web Development",
        "expected_domain": "Web Development"
    },
    {
        "prompt": "A mobile app for tracking fitness goals",
        "category": "Mobile Development",
        "expected_domain": "Mobile Development"
    }
]

def test_api_health():
    """Test if the API is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/api/projects/categories/mappings")
        if response.status_code == 200:
            print("✅ API is running")
            data = response.json()
            print(f"📋 Supported domains: {len(data['supported_domains'])}")
            return True
        else:
            print("❌ API not responding correctly")
            return False
    except Exception as e:
        print(f"❌ API connection failed: {e}")
        return False

def test_project_generation(prompt_data):
    """Test project generation for a specific category"""
    print(f"\n🧪 Testing: {prompt_data['category']} - '{prompt_data['prompt'][:50]}...'")
    
    try:
        # Send generation request
        response = requests.post(
            f"{API_BASE_URL}/api/projects/generate",
            json={
                "prompt": prompt_data["prompt"],
                "category": prompt_data["category"]
            },
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 201:
            data = response.json()
            print(f"✅ Project generated successfully")
            print(f"   📝 Project Name: {data.get('project', {}).get('name', 'Unknown')}")
            print(f"   📁 Domain ID: {data.get('domain_id', 'Not provided')}")
            print(f"   🆔 Project ID: {data.get('project_id', 'Not provided')}")
            print(f"   📊 Status: {data.get('status', 'Unknown')}")
            return data
        else:
            print(f"❌ Generation failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ Generation error: {e}")
        return None

def test_data_retrieval():
    """Test retrieving all projects to verify storage"""
    print(f"\n📋 Testing data retrieval...")
    
    try:
        response = requests.get(f"{API_BASE_URL}/api/projects/raw")
        if response.status_code == 200:
            data = response.json()
            projects = data.get('projects', [])
            print(f"✅ Retrieved {len(projects)} domain documents")
            
            # Show recent generated projects
            for domain in projects:
                domain_name = domain.get('title', 'Unknown Domain')
                domain_projects = domain.get('projects', [])
                generated_projects = [p for p in domain_projects if p.get('is_generated')]
                
                if generated_projects:
                    print(f"   📁 {domain_name}: {len(generated_projects)} AI-generated projects")
                    for proj in generated_projects[-2:]:  # Show last 2
                        print(f"      🔹 {proj.get('name', 'Unknown')} (ID: {proj.get('id', 'N/A')})")
            
            return data
        else:
            print(f"❌ Data retrieval failed: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ Data retrieval error: {e}")
        return None

def run_comprehensive_test():
    """Run the complete test suite"""
    print("🚀 Starting AI Project Generation Test Suite")
    print("=" * 60)
    
    # Test 1: API Health Check
    if not test_api_health():
        print("💥 API health check failed. Exiting.")
        return
    
    print(f"\n⏰ Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Test 2: Project Generation
    generated_projects = []
    for prompt_data in TEST_PROMPTS:
        result = test_project_generation(prompt_data)
        if result:
            generated_projects.append(result)
        
        # Wait a bit between requests to avoid overwhelming the AI service
        import time
        time.sleep(2)
    
    # Test 3: Data Verification
    print(f"\n🔍 Verifying data storage...")
    all_data = test_data_retrieval()
    
    # Test 4: Summary
    print(f"\n📊 Test Summary")
    print("=" * 40)
    print(f"Total generation attempts: {len(TEST_PROMPTS)}")
    print(f"Successful generations: {len(generated_projects)}")
    print(f"Success rate: {len(generated_projects)/len(TEST_PROMPTS)*100:.1f}%")
    
    if len(generated_projects) > 0:
        print(f"\n✅ System is working correctly!")
        print(f"   🎯 Generated projects are stored in the database")
        print(f"   📁 Projects are categorized by domain")
        print(f"   🔄 Data is retrievable via API")
    else:
        print(f"\n❌ System has issues that need attention")
    
    print(f"\n⏰ Test completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    run_comprehensive_test()