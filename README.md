Note this is *mostly* a mirror of the internal repo, just with some specific config/ci/cd removed.

# IP Echo Application

A simple Flask web application that returns the IP address of the connecting client with reverse proxy support.

## Features

- Returns the client's real IP address
- Supports reverse proxy headers (X-Forwarded-For, X-Real-IP, etc.)
- Health check endpoint
- Debug endpoint for troubleshooting
- Docker support

## IPv6 Support and Traefik Configuration

### The Problem

When using Traefik as a reverse proxy, IPv6 clients might see Traefik's IPv4 address instead of their own IPv6 address. This happens because:

1. Traefik might not be properly forwarding IPv6 addresses in headers
2. The default configuration doesn't explicitly handle IPv6 forwarding
3. Headers might be missing or incorrectly set

### The Solution

The application has been updated with:

1. **Enhanced IP detection logic** - Better validation of proxy headers
2. **Debug headers** - Response headers showing what's being received
3. **Debug endpoint** - `/debug` route to inspect all headers and connection info
4. **Traefik middleware** - Explicit header forwarding configuration

### Traefik Configuration

The `docker-compose.traefik.yml` file now includes middleware that explicitly forwards:

- `X-Real-IP` with the client's actual IP
- `X-Forwarded-For` with the client's actual IP  
- `X-Forwarded-Proto` with the protocol (http/https)
- `X-Forwarded-Host` with the original host header

### Testing IPv6

Use the included test script to debug IPv6 connectivity:

```bash
# Test local instance
python3 test_ipv6.py

# Test with Traefik
python3 test_ipv6.py https://echo.dragon2611.net
```

The test script will show:
- IPv6 connectivity status
- All response headers
- Debug information about IP detection

### Manual Debugging

1. **Check response headers** - Look for `X-Debug-*` headers in responses
2. **Use the debug endpoint** - Visit `/debug` to see all connection details
3. **Check Traefik logs** - Look for IP forwarding issues in Traefik access logs

## Usage

### Direct Connection

```bash
docker-compose up
# Access at http://localhost:8000
```

### With Traefik

```bash
docker-compose -f docker-compose.traefik.yml up
# Access at https://echo.dragon2611.net
```

## Endpoints

- `/` - Returns the client's IP address
- `/health` - Health check endpoint
- `/debug` - Debug information about the connection

## Troubleshooting

### IPv6 Not Working

1. Check if Traefik is properly configured with the new middleware
2. Verify that your Traefik instance supports IPv6
3. Check the debug headers in responses
4. Use the `/debug` endpoint to see what's being received

### Headers Not Forwarding

1. Ensure Traefik middleware is properly configured
2. Check Traefik logs for errors
3. Verify network configuration allows proper forwarding

## Requirements

- Python 3.7+
- Flask 3.0.0
- Docker (optional)
- Traefik (optional, for reverse proxy)
