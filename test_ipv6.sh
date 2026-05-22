#!/bin/bash

echo "=== IPv6 Test for IP Echo ==="
echo

# Test local instance
echo "1. Testing local instance:"
curl -s http://localhost:8000
echo -e "\n"

# Test with headers
echo "2. Testing with headers:"
curl -s -I http://localhost:8000 | grep -E "(X-Debug-|HTTP/)"
echo

# Test debug endpoint
echo "3. Testing debug endpoint:"
curl -s http://localhost:8000/debug
echo -e "\n"

# Test IPv6 specifically
echo "4. Testing IPv6 connection:"
curl -6 -s http://localhost:8000 2>/dev/null || echo "IPv6 connection failed"
echo -e "\n"

# Test with Traefik if URL provided
if [ -n "$1" ]; then
    echo "5. Testing with Traefik ($1):"
    curl -s -I "$1" | grep -E "(X-Debug-|HTTP/)"
    echo
    
    echo "6. Testing Traefik debug endpoint:"
    curl -s "$1/debug"
    echo -e "\n"
fi

echo "=== Test Complete ==="
