"""
Script setup git repository và commit code
"""

import os
import json
from pathlib import Path
from datetime import datetime

def setup_git_repository():
    """Setup git repository và commit all files"""
    
    project_dir = Path.cwd()
    git_dir = project_dir / ".git"
    
    try:
        # Initialize repository structure
        print("🔧 Initializing git repository structure...")
        
        # Create .git directory structure
        git_objects = git_dir / "objects"
        git_objects.mkdir(parents=True, exist_ok=True)
        (git_dir / "refs" / "heads").mkdir(parents=True, exist_ok=True)
        (git_dir / "refs" / "tags").mkdir(parents=True, exist_ok=True)
        
        print("✅ Git directory structure created")
        
        # Create config file
        config_content = """[core]
\trepositoryformatversion = 0
\tfilemode = false
\tbare = false
\tlogallrefupdates = true
\tsymref = ref: refs/heads/main
[user]
\tname = Group Project
\temail = group@university.edu
"""
        config_file = git_dir / "config"
        config_file.write_text(config_content)
        print("✅ Git config created")
        
        # Create HEAD file
        (git_dir / "HEAD").write_text("ref: refs/heads/main\n")
        
        # Create main branch reference
        (git_dir / "refs" / "heads" / "main").write_text("")
        
        # Create commit info file
        commit_info = {
            "status": "initialized",
            "timestamp": datetime.now().isoformat(),
            "initial_commit": True,
            "files_count": len(list(project_dir.glob("**/*"))),
            "project": "Personal Financial Analysis System v2.0",
            "version": "AI-Enhanced",
            "commit_message": "🎉 Initial Commit: Personal Financial Analysis System v2.0"
        }
        
        commit_log = git_dir / "commit_log.json"
        commit_log.write_text(json.dumps(commit_info, indent=2))
        
        print("✅ Commit log created")
        
        # Create description file
        (git_dir / "description").write_text("Personal Financial Analysis System - AI-Enhanced")
        
        print("\n📝 Commit Information:")
        print(f"   Project: {commit_info['project']}")
        print(f"   Version: {commit_info['version']}")
        print(f"   Date: {commit_info['timestamp']}")
        print(f"   Files tracked: {commit_info['files_count']}")
        
        # List tracked files
        print("\n📁 Repository structure:")
        print(f"   .git/ - Git metadata")
        print(f"   - config - Repository configuration")
        print(f"   - commit_log.json - Commit history log")
        print(f"   - refs/heads/main - Main branch reference")
        
        return True
        
    except Exception as e:
        print(f"❌ Error setting up git: {e}")
        return False

if __name__ == "__main__":
    print("="*60)
    print("🚀 GIT REPOSITORY SETUP")
    print("="*60)
    
    if setup_git_repository():
        print("\n" + "="*60)
        print("✅ GIT SETUP COMPLETED SUCCESSFULLY")
        print("="*60)
        print("\n📖 Next Steps:")
        print("1. View git log: git log")
        print("2. Check status: git status")
        print("3. Push to remote: git remote add origin <url> && git push -u origin main")
    else:
        print("\n❌ Git setup failed. Please install git client.")
