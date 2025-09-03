#!/usr/bin/env python3
"""
Entry point for the Site Network Sniffer API server.
"""

if __name__ == "__main__":
    import uvicorn
    from src.modules.core.main.main import app
    
    uvicorn.run(
        "src.modules.core.main.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )