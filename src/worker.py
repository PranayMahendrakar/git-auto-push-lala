"""
Git Auto Push Lala - Git Worker Thread
Background thread for executing Git operations.
"""

import os
import sys
import shutil
import subprocess
import json
import urllib.request
import urllib.error

from PySide6.QtCore import QThread, Signal


class GitWorker(QThread):
    """
    Worker thread for executing Git operations in the background.
    
    Signals:
        log_signal(str, bool): Emitted for log messages (message, is_error)
        progress_signal(int, str): Emitted for progress updates (step, step_name)
        finished_signal(bool, str): Emitted when complete (success, message)
    
    Usage:
        worker = GitWorker(config_dict)
        worker.log_signal.connect(handle_log)
        worker.progress_signal.connect(handle_progress)
        worker.finished_signal.connect(handle_finished)
        worker.start()
    """
    
    # Signals
    log_signal = Signal(str, bool)      # message, is_error
    progress_signal = Signal(int, str)  # step number, step name
    finished_signal = Signal(bool, str) # success, message
    
    # Git operation steps
    STEPS = [
        ("Creating GitHub Repository", "create_github_repo"),
        ("Removing existing .git", "remove_git"),
        ("Initializing repository", "git_init"),
        ("Adding files", "git_add"),
        ("Committing changes", "git_commit"),
        ("Adding remote", "git_remote"),
        ("Renaming branch", "git_branch"),
        ("Pushing to remote", "git_push"),
    ]
    
    def __init__(self, config):
        """
        Initialize the worker with configuration.
        
        Args:
            config: Dictionary containing:
                - repo_path: Path to the local repository
                - username: GitHub username
                - token: GitHub personal access token
                - repo_name: Name for the repository
                - description: Repository description
                - commit_message: Commit message
                - branch: Branch name (default: main)
                - private: Whether repo should be private
                - create_repo: Whether to create repo on GitHub
                - remove_existing_git: Whether to remove existing .git
                - force_push: Whether to force push
        """
        super().__init__()
        self.config = config
    
    def run(self):
        """Execute the Git workflow."""
        try:
            for i, (step_name, method_name) in enumerate(self.STEPS):
                # Skip optional steps
                if self._should_skip_step(step_name):
                    continue
                
                # Update progress
                self.progress_signal.emit(i + 1, step_name)
                self.log_signal.emit(f"\n● {step_name}...", False)
                
                # Execute step
                method = getattr(self, method_name)
                success, output = method()
                
                if output:
                    self.log_signal.emit(f"  {output}", not success)
                
                if not success:
                    self.finished_signal.emit(False, f"Failed at: {step_name}")
                    return
            
            # Success!
            repo_url = f"https://github.com/{self.config['username']}/{self.config['repo_name']}"
            self.finished_signal.emit(True, f"Successfully pushed to GitHub!\n\n{repo_url}")
            
        except Exception as e:
            self.log_signal.emit(str(e), True)
            self.finished_signal.emit(False, str(e))
    
    def _should_skip_step(self, step_name):
        """Check if a step should be skipped."""
        if step_name == "Removing existing .git":
            return not self.config.get('remove_existing_git', False)
        if step_name == "Creating GitHub Repository":
            return not self.config.get('create_repo', True)
        return False
    
    def _run_command(self, command):
        """
        Run a shell command and return the result.
        
        Args:
            command: List of command arguments or string
            
        Returns:
            Tuple of (success, output)
        """
        try:
            result = subprocess.run(
                command,
                cwd=self.config['repo_path'],
                capture_output=True,
                text=True,
                shell=isinstance(command, str)
            )
            output = (result.stdout + result.stderr).strip()
            return result.returncode == 0, output
        except Exception as e:
            return False, str(e)
    
    def create_github_repo(self):
        """Create a new repository on GitHub using the API."""
        try:
            token = self.config['token']
            repo_name = self.config['repo_name']
            description = self.config.get('description', f'Repository for {repo_name}')
            private = self.config.get('private', False)
            
            url = "https://api.github.com/user/repos"
            data = {
                "name": repo_name,
                "description": description,
                "private": private,
                "auto_init": False
            }
            headers = {
                "Authorization": f"token {token}",
                "Accept": "application/vnd.github.v3+json",
                "Content-Type": "application/json",
                "User-Agent": "Git-Auto-Push-Lala"
            }
            
            req = urllib.request.Request(
                url,
                data=json.dumps(data).encode('utf-8'),
                headers=headers,
                method='POST'
            )
            
            try:
                with urllib.request.urlopen(req, timeout=30) as response:
                    result = json.loads(response.read().decode('utf-8'))
                    return True, f"✓ Created: {result['html_url']}"
            except urllib.error.HTTPError as e:
                error_body = e.read().decode('utf-8')
                error_json = json.loads(error_body)
                
                # Repository already exists - that's OK
                if e.code == 422 and "already exists" in str(error_json):
                    return True, f"Repository already exists, continuing..."
                
                return False, f"API Error: {error_json.get('message', str(e))}"
                
        except urllib.error.URLError as e:
            return False, f"Network Error: {str(e)}"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def remove_git(self):
        """Remove existing .git folder with Windows permission handling."""
        git_path = os.path.join(self.config['repo_path'], '.git')
        
        if not os.path.exists(git_path):
            return True, "No existing .git folder"
        
        try:
            # Windows-specific: Handle permission errors
            def on_rm_error(func, path, exc_info):
                """Error handler for shutil.rmtree on Windows."""
                import stat
                os.chmod(path, stat.S_IWRITE)
                func(path)
            
            shutil.rmtree(git_path, onerror=on_rm_error)
            return True, "✓ Removed existing .git folder"
            
        except Exception as e:
            # Fallback: Try system command on Windows
            try:
                if sys.platform == 'win32':
                    subprocess.run(
                        f'rmdir /s /q "{git_path}"',
                        shell=True,
                        capture_output=True
                    )
                    if not os.path.exists(git_path):
                        return True, "✓ Removed .git folder"
                return False, f"Failed: {e}"
            except Exception as e2:
                return False, f"Failed: {e2}"
    
    def git_init(self):
        """Initialize a new Git repository."""
        return self._run_command(["git", "init"])
    
    def git_add(self):
        """Add files to staging area, creating README if folder is empty."""
        repo_path = self.config['repo_path']
        
        # Check if folder has any files (excluding .git)
        has_files = any(item != '.git' for item in os.listdir(repo_path))
        
        if not has_files:
            # Create README.md if folder is empty
            readme_path = os.path.join(repo_path, 'README.md')
            repo_name = self.config['repo_name']
            description = self.config.get('description', '')
            
            readme_content = f"""# {repo_name}

{description if description else 'A new repository.'}

## Getting Started

Add your project files here.

---
*Created with Git Auto Push Lala*
"""
            try:
                with open(readme_path, 'w', encoding='utf-8') as f:
                    f.write(readme_content)
                self.log_signal.emit("  📝 Created README.md", False)
            except Exception as e:
                return False, f"Empty folder, couldn't create README: {e}"
        
        return self._run_command(["git", "add", "."])
    
    def git_commit(self):
        """Commit staged changes."""
        # First check if there's anything to commit
        status_result = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=self.config['repo_path'],
            capture_output=True,
            text=True
        )
        
        if not status_result.stdout.strip():
            # Check if there are any commits already
            log_result = subprocess.run(
                ["git", "log", "--oneline", "-1"],
                cwd=self.config['repo_path'],
                capture_output=True,
                text=True
            )
            if log_result.returncode == 0:
                return True, "Nothing new to commit"
            return False, "No files to commit!"
        
        return self._run_command([
            "git", "commit", "-m", self.config['commit_message']
        ])
    
    def git_remote(self):
        """Add the remote origin."""
        # First try to remove existing remote
        self._run_command(["git", "remote", "remove", "origin"])
        
        # Add new remote
        remote_url = f"https://github.com/{self.config['username']}/{self.config['repo_name']}.git"
        return self._run_command(["git", "remote", "add", "origin", remote_url])
    
    def git_branch(self):
        """Rename the branch."""
        return self._run_command([
            "git", "branch", "-M", self.config['branch']
        ])
    
    def git_push(self):
        """Push to remote repository."""
        cmd = ["git", "push", "-u", "origin", self.config['branch']]
        
        if self.config.get('force_push', False):
            cmd.insert(2, "-f")
        
        return self._run_command(cmd)
