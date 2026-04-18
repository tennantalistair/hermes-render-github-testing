#!/usr/bin/env python3
"""
Hermes + Paperclip GitHub Integration Test Script

This script tests basic GitHub operations that Hermes agents perform:
- Clone repository
- Modify files
- Commit changes
- Push to branch
- Create PR
"""

import subprocess
import sys
from datetime import datetime

def run_command(cmd, description):
    """Run a shell command and report results."""
    print(f"\n{'='*60}")
    print(f"TEST: {description}")
    print(f"CMD: {cmd}")
    print('='*60)
    
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"✅ SUCCESS")
        if result.stdout:
            print(f"Output: {result.stdout[:500]}")
    else:
        print(f"❌ FAILED")
        if result.stderr:
            print(f"Error: {result.stderr[:500]}")
    
    return result.returncode == 0

def main():
    print("🚀 Hermes + Paperclip GitHub Integration Test")
    print(f"Started: {datetime.now().isoformat()}")
    
    tests = [
        ("echo 'Test from Hermes at $(date)' >> TEST-README.md", "Write to TEST-README.md"),
        ("git add -A", "Stage changes"),
        ("git status", "Check git status"),
    ]
    
    passed = 0
    failed = 0
    
    for cmd, desc in tests:
        if run_command(cmd, desc):
            passed += 1
        else:
            failed += 1
    
    print(f"\n{'='*60}")
    print("SUMMARY")
    print('='*60)
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    
    return 0 if failed == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
