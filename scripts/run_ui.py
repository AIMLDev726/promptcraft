#!/usr/bin/env python3
"""
Streamlit UI launcher for PromptCraft.
Run this script to start the PromptCraft web interface.
"""

import subprocess
import sys
import os
from pathlib import Path

def main():
    """Launch the PromptCraft Streamlit UI."""
    print("🎨 Launching PromptCraft UI...")
    
    # Get the path to the ui.py file
    current_dir = Path(__file__).parent
    ui_path = current_dir / "promptcraft" / "ui.py"
    
    if not ui_path.exists():
        print(f"❌ UI file not found at {ui_path}")
        sys.exit(1)
    
    try:
        # Launch Streamlit with the UI file
        cmd = [
            sys.executable, "-m", "streamlit", "run", str(ui_path),
            "--server.port", "8501",
            "--server.address", "localhost",
            "--server.headless", "false",
            "--browser.gatherUsageStats", "false"
        ]
        
        print(f"🚀 Starting Streamlit server...")
        print(f"📡 Server will be available at: http://localhost:8501")
        print(f"🔧 Running command: {' '.join(cmd)}")
        
        subprocess.run(cmd, check=True)
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to launch Streamlit: {e}")
        print("💡 Make sure Streamlit is installed: pip install streamlit")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n👋 PromptCraft UI closed.")
    except FileNotFoundError:
        print("❌ Streamlit not found. Please install it: pip install streamlit")
        sys.exit(1)


if __name__ == "__main__":
    main()
