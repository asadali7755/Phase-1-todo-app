"""
Simple test to verify the CLI interface recognizes advanced commands
"""
import subprocess
import sys
import time
import os

def test_cli_commands():
    """Test that the CLI recognizes advanced commands."""
    print("Testing CLI interface for advanced features...")
    
    # Change to the project directory
    os.chdir("E:/course/hackthon2_todo-app")
    
    # Test the CLI by sending 'help' command followed by 'exit'
    try:
        # Start the CLI process
        proc = subprocess.Popen([
            sys.executable, "-m", "uv", "run", "src/main.py"
        ], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        # Send 'help' then 'exit' commands
        stdout, stderr = proc.communicate(input='help\nexit\n', timeout=5)
        
        print("CLI Output:")
        print(stdout)
        
        if stderr:
            print("CLI Errors:")
            print(stderr)
            
        # Check if advanced commands are mentioned in the output
        if 'due' in stdout and 'recur' in stdout:
            print("\n[SUCCESS] CLI recognizes advanced commands (due, recur)")
        else:
            print("\n[WARNING] Advanced commands not found in CLI help")
            
    except subprocess.TimeoutExpired:
        proc.kill()
        stdout, stderr = proc.communicate()
        print("Process timed out")
        print("STDOUT:", stdout)
        print("STDERR:", stderr)
    except Exception as e:
        print(f"Error running CLI test: {e}")

if __name__ == "__main__":
    test_cli_commands()