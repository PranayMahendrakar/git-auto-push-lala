"""
Git Auto Push Lala - Utility Functions
Helper functions and utilities.
"""

import os
import re
import subprocess
from pathlib import Path


def clean_repo_name(name):
    """
    Clean a folder name to be a valid GitHub repository name.
    
    GitHub repo names can contain:
    - Letters (a-z, A-Z)
    - Numbers (0-9)
    - Hyphens (-)
    - Underscores (_)
    - Periods (.)
    
    Args:
        name: Raw folder/repo name
        
    Returns:
        Cleaned repository name
    """
    # Replace spaces with hyphens
    cleaned = name.replace(" ", "-")
    
    # Remove parentheses and brackets
    cleaned = re.sub(r'[\(\)\[\]\{\}]', '', cleaned)
    
    # Remove any other invalid characters
    cleaned = re.sub(r'[^a-zA-Z0-9\-_.]', '', cleaned)
    
    # Remove leading/trailing hyphens or periods
    cleaned = cleaned.strip('-.')
    
    # Replace multiple hyphens with single hyphen
    cleaned = re.sub(r'-+', '-', cleaned)
    
    return cleaned


def is_git_repository(path):
    """
    Check if a path is a Git repository.
    
    Args:
        path: Path to check
        
    Returns:
        True if path contains a .git folder
    """
    git_path = os.path.join(path, '.git')
    return os.path.isdir(git_path)


def get_current_branch(repo_path):
    """
    Get the current branch name of a repository.
    
    Args:
        repo_path: Path to the Git repository
        
    Returns:
        Branch name or None if not a git repo
    """
    try:
        result = subprocess.run(
            ["git", "branch", "--show-current"],
            cwd=repo_path,
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception:
        pass
    return None


def get_remote_url(repo_path, remote_name="origin"):
    """
    Get the URL of a remote.
    
    Args:
        repo_path: Path to the Git repository
        remote_name: Name of the remote (default: origin)
        
    Returns:
        Remote URL or None if not found
    """
    try:
        result = subprocess.run(
            ["git", "remote", "get-url", remote_name],
            cwd=repo_path,
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception:
        pass
    return None


def count_files(path, exclude_git=True):
    """
    Count files in a directory.
    
    Args:
        path: Directory path
        exclude_git: Whether to exclude .git folder
        
    Returns:
        Number of files
    """
    count = 0
    for root, dirs, files in os.walk(path):
        if exclude_git and '.git' in dirs:
            dirs.remove('.git')
        count += len(files)
    return count


def get_folder_size(path, exclude_git=True):
    """
    Get total size of a folder in bytes.
    
    Args:
        path: Directory path
        exclude_git: Whether to exclude .git folder
        
    Returns:
        Size in bytes
    """
    total = 0
    for root, dirs, files in os.walk(path):
        if exclude_git and '.git' in dirs:
            dirs.remove('.git')
        for file in files:
            filepath = os.path.join(root, file)
            try:
                total += os.path.getsize(filepath)
            except (OSError, IOError):
                pass
    return total


def format_size(size_bytes):
    """
    Format bytes as human-readable string.
    
    Args:
        size_bytes: Size in bytes
        
    Returns:
        Formatted string (e.g., "1.5 MB")
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} PB"


def is_git_installed():
    """
    Check if Git is installed and accessible.
    
    Returns:
        True if git command is available
    """
    try:
        result = subprocess.run(
            ["git", "--version"],
            capture_output=True,
            text=True
        )
        return result.returncode == 0
    except Exception:
        return False


def get_git_version():
    """
    Get the installed Git version.
    
    Returns:
        Git version string or None
    """
    try:
        result = subprocess.run(
            ["git", "--version"],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception:
        pass
    return None


def validate_github_token(token):
    """
    Basic validation of GitHub token format.
    
    Args:
        token: Token string to validate
        
    Returns:
        True if token appears valid
    """
    if not token:
        return False
    
    # Classic tokens start with 'ghp_' (40 chars after prefix)
    # Fine-grained tokens start with 'github_pat_'
    if token.startswith('ghp_') and len(token) >= 40:
        return True
    if token.startswith('github_pat_') and len(token) >= 40:
        return True
    
    # Legacy tokens (no prefix, 40 hex chars)
    if len(token) == 40 and all(c in '0123456789abcdef' for c in token.lower()):
        return True
    
    return False


def open_url(url):
    """
    Open a URL in the default browser.
    
    Args:
        url: URL to open
    """
    import webbrowser
    webbrowser.open(url)


def open_folder(path):
    """
    Open a folder in the system file explorer.
    
    Args:
        path: Folder path to open
    """
    import subprocess
    import sys
    
    if sys.platform == 'win32':
        os.startfile(path)
    elif sys.platform == 'darwin':
        subprocess.run(['open', path])
    else:
        subprocess.run(['xdg-open', path])
