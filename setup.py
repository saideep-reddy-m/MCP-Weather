#!/usr/bin/env python3
"""
Setup script for MCP Weather Server
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run a shell command and return the result."""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"❌ Command failed: {cmd}")
            print(f"Error: {result.stderr}")
            return False
        return True
    except Exception as e:
        print(f"❌ Error running command: {e}")
        return False

def main():
    """Main setup function."""
    print("🌤️  Setting up MCP Weather Server")
    print("=" * 40)
    
    # Get current directory
    current_dir = Path.cwd()
    print(f"📁 Project directory: {current_dir}")
    
    # Check if virtual environment exists
    venv_path = current_dir / ".venv"
    if not venv_path.exists():
        print("📦 Creating virtual environment...")
        if not run_command("uv venv"):
            return False
    
    # Install dependencies
    print("📦 Installing dependencies...")
    if not run_command("uv sync"):
        return False
    
    # Run tests
    print("🧪 Running tests...")
    if not run_command("source .venv/bin/activate && python test_server.py"):
        return False
    
    # Generate Claude Desktop config
    config_path = current_dir / "claude_config.json"
    claude_config = {
        "mcpServers": {
            "weather": {
                "command": "uv",
                "args": ["run", "python", "server.py"],
                "cwd": str(current_dir)
            }
        }
    }
    
    with open(config_path, 'w') as f:
        json.dump(claude_config, f, indent=2)
    
    print("✅ Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Copy the contents of claude_config.json to your Claude Desktop MCP settings")
    print("2. Restart Claude Desktop")
    print("3. Ask Claude about weather: 'What's the weather in Tokyo?'")
    print(f"\n🔧 To test manually: mcp dev server.py")

if __name__ == "__main__":
    main()