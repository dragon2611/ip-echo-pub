#!/usr/bin/env python3
"""
Test script for the IP Echo application.
Run this after starting the application to test various scenarios.
"""

import requests
import json

def test_ip_echo(base_url="http://localhost:5000"):
    """Test the IP echo functionality."""
    
    print("Testing IP Echo Application")
    print("=" * 40)
    
    # Test 1: Basic functionality
    try:
        response = requests.get(base_url)
        print(f"✓ Basic request: {response.status_code} - IP: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Basic request failed: {e}")
        return
    
    # Test 2: Health endpoint
    try:
        response = requests.get(f"{base_url}/health")
        print(f"✓ Health check: {response.status_code} - {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Health check failed: {e}")
    
    # Test 3: With X-Forwarded-For header
    try:
        headers = {"X-Forwarded-For": "203.0.113.1"}
        response = requests.get(base_url, headers=headers)
        print(f"✓ X-Forwarded-For: {response.status_code} - IP: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"✗ X-Forwarded-For test failed: {e}")
    
    # Test 4: With X-Real-IP header
    try:
        headers = {"X-Real-IP": "198.51.100.1"}
        response = requests.get(base_url, headers=headers)
        print(f"✓ X-Real-IP: {response.status_code} - IP: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"✗ X-Real-IP test failed: {e}")
    
    # Test 5: With Cloudflare header
    try:
        headers = {"CF-Connecting-IP": "192.0.2.1"}
        response = requests.get(base_url, headers=headers)
        print(f"✓ CF-Connecting-IP: {response.status_code} - IP: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"✗ CF-Connecting-IP test failed: {e}")
    
    # Test 6: Multiple X-Forwarded-For IPs
    try:
        headers = {"X-Forwarded-For": "203.0.113.1, 10.0.0.1"}
        response = requests.get(base_url, headers=headers)
        print(f"✓ Multiple X-Forwarded-For: {response.status_code} - IP: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Multiple X-Forwarded-For test failed: {e}")

if __name__ == "__main__":
    test_ip_echo()
