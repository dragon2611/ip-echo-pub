#!/usr/bin/env python3
"""
Simple IP Echo Web Application
Returns the IP address of the connecting client with reverse proxy support.
"""

from flask import Flask, request
import os
import json

app = Flask(__name__)

def get_client_ip():
    """
    Get the client IP address, checking reverse proxy headers first.
    Common headers used by reverse proxies:
    - X-Forwarded-For: Most common, contains comma-separated list
    - X-Real-IP: Single IP address
    - X-Client-IP: Alternative header
    - CF-Connecting-IP: Cloudflare specific
    - X-Forwarded-Proto: Protocol (http/https)
    - X-Forwarded-Host: Original host header
    """
    
    # Check for reverse proxy headers (in order of preference)
    proxy_headers = [
        'CF-Connecting-IP',      # Cloudflare
        'X-Forwarded-For',       # Most common
        'X-Real-IP',            # Nginx
        'X-Client-IP',          # Alternative
        'X-Forwarded',          # Alternative
    ]
    
    for header in proxy_headers:
        if header in request.headers:
            ip = request.headers[header]
            # X-Forwarded-For can contain multiple IPs, take the first one
            if header == 'X-Forwarded-For':
                ip = ip.split(',')[0].strip()
            
            # Validate that we got a valid IP
            if ip and ip.strip():
                return ip.strip()
    
    # Fall back to direct connection IP
    return request.remote_addr

@app.route('/')
def echo_ip():
    """Return the client IP address."""
    client_ip = get_client_ip()
    return client_ip

@app.route('/debug')
def debug():
    """Debug endpoint to see all headers and connection info."""
    # Filter out cookie-related headers for privacy
    headers = {k: v for k, v in request.headers.items() if 'cookie' not in k.lower()}
    debug_info = {
        'remote_addr': request.remote_addr,
        'headers': headers,
        'client_ip': get_client_ip(),
        'url': request.url,
        'method': request.method,
        'user_agent': request.headers.get('User-Agent', 'Not Set'),
    }

    # Pretty-print JSON for human readability
    pretty = json.dumps(debug_info, indent=2, sort_keys=True, ensure_ascii=False)
    response = app.make_response(pretty)
    response.headers['Content-Type'] = 'application/json; charset=utf-8'
    return response

@app.route('/health')
def health():
    """Health check endpoint."""
    return 'OK'

if __name__ == '__main__':
    # Get port from environment variable or default to 5000
    port = int(os.environ.get('PORT', 5000))
    
    # Run in production mode for Docker
    app.run(host='0.0.0.0', port=port, debug=False)
