"""
Git Auto Push Lala
A professional Git repository manager for GitHub.
"""

__version__ = "1.0.0"
__author__ = "PranayMahendrakar"
__email__ = ""
__description__ = "Create repositories & push to GitHub in one click"

from .app import GitAutoPushLala, main
from .worker import GitWorker
from .styles import Colors, Styles
from .widgets import ModernCard, ModernInput, ModernCheckbox, ModernLabel, StatusLabel
from .dialogs import ModernDialog, show_success, show_error, show_warning, show_info, show_question

__all__ = [
    'GitAutoPushLala',
    'main',
    'GitWorker',
    'Colors',
    'Styles',
    'ModernCard',
    'ModernInput',
    'ModernCheckbox',
    'ModernLabel',
    'StatusLabel',
    'ModernDialog',
    'show_success',
    'show_error',
    'show_warning',
    'show_info',
    'show_question',
]
