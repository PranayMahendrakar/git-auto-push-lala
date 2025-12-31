"""
Git Auto Push Lala - Main Application
The main application window and entry point.
"""

import sys
import os

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QLineEdit, QFileDialog, QTextEdit,
    QProgressBar, QFormLayout, QComboBox, QScrollArea
)
from PySide6.QtCore import Qt, QSettings
from PySide6.QtGui import QFont, QPalette, QColor

from .styles import Colors, Styles
from .widgets import ModernCard, ModernInput, ModernCheckbox, ModernLabel, StatusLabel
from .dialogs import ModernDialog, show_success, show_error, show_warning, show_question
from .worker import GitWorker
from .utils import clean_repo_name, is_git_installed


# Application metadata
APP_NAME = "Git Auto Push Lala"
APP_VERSION = "1.0.0"
APP_AUTHOR = "PranayMahendrakar"
ORG_NAME = "GitAutoPushLala"


class GitAutoPushLala(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.setMinimumSize(900, 850)
        
        # Initialize
        self.worker = None
        self.settings = QSettings(ORG_NAME, "Pro")
        
        # Check Git installation
        if not is_git_installed():
            show_error(
                self, 
                "Git Not Found", 
                "Git is not installed or not in PATH.\n\nPlease install Git from git-scm.com"
            )
        
        # Setup UI
        self._setup_ui()
        self._load_settings()
    
    def _setup_ui(self):
        """Set up the main UI."""
        # Scroll area for responsiveness
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setStyleSheet("QScrollArea { border: none; }")
        self.setCentralWidget(scroll)
        
        # Central widget
        central = QWidget()
        scroll.setWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(40, 30, 40, 40)
        
        # Header
        self._create_header(main_layout)
        
        # GitHub Account Card
        self._create_account_card(main_layout)
        
        # Project Folder Card
        self._create_folder_card(main_layout)
        
        # Repository Settings Card
        self._create_repo_card(main_layout)
        
        # Options Card
        self._create_options_card(main_layout)
        
        # Action Button
        self._create_action_button(main_layout)
        
        # Progress Section
        self._create_progress_section(main_layout)
        
        # Log Output Card
        self._create_log_card(main_layout)
        
        main_layout.addStretch()
        
        # Apply styles
        self.setStyleSheet(Styles.get_main_stylesheet())
    
    def _create_header(self, layout):
        """Create the header section."""
        header_widget = QWidget()
        header_layout = QVBoxLayout(header_widget)
        header_layout.setSpacing(8)
        
        # Logo and title row
        title_row = QHBoxLayout()
        
        logo = QLabel("🚀")
        logo.setStyleSheet("font-size: 42px;")
        title_row.addWidget(logo)
        
        title_text = QVBoxLayout()
        title_text.setSpacing(2)
        
        title = QLabel("Git Auto Push")
        title.setStyleSheet(f"""
            color: {Colors.TEXT_PRIMARY};
            font-size: 32px;
            font-weight: bold;
        """)
        title_text.addWidget(title)
        
        subtitle = QLabel("Lala Edition")
        subtitle.setStyleSheet(f"""
            color: {Colors.PRIMARY_LIGHT};
            font-size: 16px;
            font-weight: 600;
            letter-spacing: 2px;
        """)
        title_text.addWidget(subtitle)
        
        title_row.addLayout(title_text)
        title_row.addStretch()
        
        # Version badge
        version_label = QLabel(f"v{APP_VERSION}")
        version_label.setStyleSheet(f"""
            color: {Colors.TEXT_MUTED};
            background-color: {Colors.BG_CARD};
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 12px;
        """)
        title_row.addWidget(version_label)
        
        header_layout.addLayout(title_row)
        
        # Tagline
        tagline = QLabel("Create repositories & push to GitHub in one click")
        tagline.setStyleSheet(f"color: {Colors.TEXT_MUTED}; font-size: 14px;")
        header_layout.addWidget(tagline)
        
        layout.addWidget(header_widget)
    
    def _create_account_card(self, layout):
        """Create the GitHub account card."""
        card = ModernCard("GitHub Account", "👤")
        
        form = QFormLayout()
        form.setSpacing(16)
        form.setLabelAlignment(Qt.AlignRight)
        
        # Username
        self.username_input = ModernInput("Your GitHub username")
        self.username_input.setText("PranayMahendrakar")
        self.username_input.textChanged.connect(self._update_url_preview)
        form.addRow(ModernLabel("Username"), self.username_input)
        
        # Token
        token_row = QHBoxLayout()
        token_row.setSpacing(10)
        
        self.token_input = ModernInput("GitHub Personal Access Token")
        self.token_input.setEchoMode(QLineEdit.Password)
        token_row.addWidget(self.token_input)
        
        self.show_token_btn = QPushButton("👁")
        self.show_token_btn.setObjectName("iconBtn")
        self.show_token_btn.setFixedSize(44, 44)
        self.show_token_btn.setCheckable(True)
        self.show_token_btn.setCursor(Qt.PointingHandCursor)
        self.show_token_btn.clicked.connect(self._toggle_token_visibility)
        token_row.addWidget(self.show_token_btn)
        
        form.addRow(ModernLabel("Token"), token_row)
        
        # Token help
        token_help = QLabel(
            f"Need a token? <a href='https://github.com/settings/tokens' "
            f"style='color: {Colors.PRIMARY_LIGHT};'>Create one here</a> with 'repo' scope"
        )
        token_help.setOpenExternalLinks(True)
        token_help.setStyleSheet(f"color: {Colors.TEXT_MUTED}; font-size: 12px;")
        form.addRow("", token_help)
        
        # Save token checkbox
        self.save_token_checkbox = ModernCheckbox("Remember token securely")
        self.save_token_checkbox.setChecked(True)
        form.addRow("", self.save_token_checkbox)
        
        card.addLayout(form)
        layout.addWidget(card)
    
    def _create_folder_card(self, layout):
        """Create the project folder card."""
        card = ModernCard("Project Folder", "📁")
        
        folder_row = QHBoxLayout()
        folder_row.setSpacing(12)
        
        self.folder_input = ModernInput("Select your project folder...")
        self.folder_input.textChanged.connect(self._update_repo_name)
        folder_row.addWidget(self.folder_input)
        
        browse_btn = QPushButton("Browse")
        browse_btn.setObjectName("secondaryBtn")
        browse_btn.setFixedWidth(100)
        browse_btn.setCursor(Qt.PointingHandCursor)
        browse_btn.clicked.connect(self._browse_folder)
        folder_row.addWidget(browse_btn)
        
        card.addLayout(folder_row)
        layout.addWidget(card)
    
    def _create_repo_card(self, layout):
        """Create the repository settings card."""
        card = ModernCard("Repository Settings", "📦")
        
        form = QFormLayout()
        form.setSpacing(16)
        form.setLabelAlignment(Qt.AlignRight)
        
        # Repo name
        self.repo_name_input = ModernInput("Auto-generated from folder name")
        self.repo_name_input.textChanged.connect(self._update_url_preview)
        form.addRow(ModernLabel("Repo Name"), self.repo_name_input)
        
        # URL preview
        self.url_preview = QLabel("")
        self.url_preview.setStyleSheet(f"color: {Colors.SUCCESS}; font-size: 13px; padding: 8px 0;")
        form.addRow("", self.url_preview)
        
        # Description
        self.description_input = ModernInput("Repository description (optional)")
        form.addRow(ModernLabel("Description"), self.description_input)
        
        # Branch
        self.branch_input = QComboBox()
        self.branch_input.setEditable(True)
        self.branch_input.addItems(["main", "master", "develop"])
        self.branch_input.setObjectName("modernCombo")
        form.addRow(ModernLabel("Branch"), self.branch_input)
        
        # Commit message
        self.commit_input = ModernInput("Your commit message")
        self.commit_input.setText("Initial commit")
        form.addRow(ModernLabel("Commit"), self.commit_input)
        
        # Private checkbox
        self.private_checkbox = ModernCheckbox("Make repository private")
        form.addRow("", self.private_checkbox)
        
        card.addLayout(form)
        layout.addWidget(card)
    
    def _create_options_card(self, layout):
        """Create the options card."""
        card = ModernCard("Options", "⚙️")
        
        options_layout = QVBoxLayout()
        options_layout.setSpacing(12)
        
        self.create_repo_checkbox = ModernCheckbox("Create GitHub repository automatically")
        self.create_repo_checkbox.setChecked(True)
        options_layout.addWidget(self.create_repo_checkbox)
        
        self.remove_git_checkbox = ModernCheckbox("Remove existing .git folder (fresh start)")
        self.remove_git_checkbox.setChecked(True)
        options_layout.addWidget(self.remove_git_checkbox)
        
        self.force_push_checkbox = ModernCheckbox("Force push (overwrites remote history)")
        self.force_push_checkbox.setStyleSheet(f"""
            QCheckBox {{ color: {Colors.WARNING}; font-size: 13px; }}
            QCheckBox::indicator {{ width: 20px; height: 20px; }}
        """)
        options_layout.addWidget(self.force_push_checkbox)
        
        card.addLayout(options_layout)
        layout.addWidget(card)
    
    def _create_action_button(self, layout):
        """Create the main action button."""
        self.push_btn = QPushButton("🚀  PUSH TO GITHUB")
        self.push_btn.setObjectName("primaryActionBtn")
        self.push_btn.setMinimumHeight(60)
        self.push_btn.setCursor(Qt.PointingHandCursor)
        self.push_btn.clicked.connect(self._start_push)
        layout.addWidget(self.push_btn)
    
    def _create_progress_section(self, layout):
        """Create the progress section."""
        progress_widget = QWidget()
        progress_layout = QVBoxLayout(progress_widget)
        progress_layout.setSpacing(12)
        
        self.progress_label = StatusLabel()
        progress_layout.addWidget(self.progress_label)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(8)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setFixedHeight(8)
        progress_layout.addWidget(self.progress_bar)
        
        layout.addWidget(progress_widget)
    
    def _create_log_card(self, layout):
        """Create the log output card."""
        card = ModernCard("Output Log", "📋")
        
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        self.log_output.setMinimumHeight(150)
        self.log_output.setObjectName("logOutput")
        card.addWidget(self.log_output)
        
        clear_btn = QPushButton("Clear Log")
        clear_btn.setObjectName("textBtn")
        clear_btn.setCursor(Qt.PointingHandCursor)
        clear_btn.clicked.connect(self.log_output.clear)
        card.addWidget(clear_btn)
        
        layout.addWidget(card)
    
    # === Event Handlers ===
    
    def _toggle_token_visibility(self, checked):
        """Toggle password visibility."""
        self.token_input.setEchoMode(
            QLineEdit.Normal if checked else QLineEdit.Password
        )
    
    def _browse_folder(self):
        """Open folder browser dialog."""
        folder = QFileDialog.getExistingDirectory(self, "Select Project Folder")
        if folder:
            self.folder_input.setText(folder)
    
    def _update_repo_name(self, path):
        """Update repo name from folder path."""
        if path:
            folder_name = os.path.basename(path.strip())
            clean_name = clean_repo_name(folder_name)
            self.repo_name_input.setText(clean_name)
    
    def _update_url_preview(self):
        """Update the URL preview label."""
        username = self.username_input.text().strip()
        repo_name = self.repo_name_input.text().strip()
        if username and repo_name:
            url = f"https://github.com/{username}/{repo_name}"
            self.url_preview.setText(f"🔗 {url}")
        else:
            self.url_preview.setText("")
    
    def _load_settings(self):
        """Load saved settings."""
        self.username_input.setText(
            self.settings.value("username", "PranayMahendrakar")
        )
        saved_token = self.settings.value("token", "")
        if saved_token:
            self.token_input.setText(saved_token)
            self.save_token_checkbox.setChecked(True)
    
    def _save_settings(self):
        """Save current settings."""
        self.settings.setValue("username", self.username_input.text().strip())
        if self.save_token_checkbox.isChecked():
            self.settings.setValue("token", self.token_input.text().strip())
        else:
            self.settings.remove("token")
    
    def _log(self, message, is_error=False):
        """Add message to log output."""
        color = Colors.ERROR if is_error else Colors.SUCCESS
        self.log_output.append(f'<span style="color: {color};">{message}</span>')
    
    def _validate_inputs(self):
        """Validate all inputs before starting."""
        if not self.folder_input.text().strip():
            show_warning(self, "Missing Input", "Please select a project folder.")
            return False
        
        if not os.path.isdir(self.folder_input.text().strip()):
            show_error(self, "Invalid Folder", "The selected folder does not exist.")
            return False
        
        if not self.username_input.text().strip():
            show_warning(self, "Missing Input", "Please enter your GitHub username.")
            return False
        
        if self.create_repo_checkbox.isChecked() and not self.token_input.text().strip():
            show_warning(
                self, 
                "Missing Token", 
                "Please enter your GitHub Personal Access Token.\n\n"
                "Create one at github.com/settings/tokens with 'repo' scope."
            )
            return False
        
        if not self.repo_name_input.text().strip():
            show_warning(self, "Missing Input", "Please enter a repository name.")
            return False
        
        if not self.commit_input.text().strip():
            show_warning(self, "Missing Input", "Please enter a commit message.")
            return False
        
        return True
    
    def _start_push(self):
        """Start the push workflow."""
        if not self._validate_inputs():
            return
        
        # Confirm force push
        if self.force_push_checkbox.isChecked():
            if not show_question(
                self,
                "Confirm Force Push",
                "Force push will OVERWRITE the remote repository!\n\n"
                "Are you sure you want to continue?"
            ):
                return
        
        # Save settings
        self._save_settings()
        
        # Build config
        config = {
            'repo_path': self.folder_input.text().strip(),
            'username': self.username_input.text().strip(),
            'token': self.token_input.text().strip(),
            'repo_name': self.repo_name_input.text().strip(),
            'description': self.description_input.text().strip(),
            'commit_message': self.commit_input.text().strip(),
            'branch': self.branch_input.currentText().strip(),
            'private': self.private_checkbox.isChecked(),
            'create_repo': self.create_repo_checkbox.isChecked(),
            'remove_existing_git': self.remove_git_checkbox.isChecked(),
            'force_push': self.force_push_checkbox.isChecked(),
        }
        
        # Reset UI
        self.log_output.clear()
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.push_btn.setEnabled(False)
        self.push_btn.setText("⏳  PUSHING...")
        self.progress_label.clear_status()
        
        # Start worker
        self.worker = GitWorker(config)
        self.worker.log_signal.connect(self._log)
        self.worker.progress_signal.connect(self._update_progress)
        self.worker.finished_signal.connect(self._on_finished)
        self.worker.start()
    
    def _update_progress(self, step, step_name):
        """Update progress display."""
        self.progress_bar.setValue(step)
        self.progress_label.set_info(f"Step {step}/8: {step_name}")
    
    def _on_finished(self, success, message):
        """Handle workflow completion."""
        self.push_btn.setEnabled(True)
        self.push_btn.setText("🚀  PUSH TO GITHUB")
        self.progress_bar.setValue(8 if success else self.progress_bar.value())
        
        if success:
            self.progress_label.set_success("Complete!")
            show_success(self, "Success! 🎉", message)
        else:
            self.progress_label.set_error("Failed")
            show_error(self, "Error", message)


def main():
    """Application entry point."""
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    # Set dark palette
    palette = QPalette()
    palette.setColor(QPalette.Window, QColor(Colors.BG_DARK))
    palette.setColor(QPalette.WindowText, QColor(Colors.TEXT_PRIMARY))
    palette.setColor(QPalette.Base, QColor(Colors.BG_CARD))
    palette.setColor(QPalette.AlternateBase, QColor(Colors.BG_CARD_HOVER))
    palette.setColor(QPalette.Text, QColor(Colors.TEXT_PRIMARY))
    palette.setColor(QPalette.Button, QColor(Colors.BG_CARD))
    palette.setColor(QPalette.ButtonText, QColor(Colors.TEXT_PRIMARY))
    palette.setColor(QPalette.Highlight, QColor(Colors.PRIMARY))
    palette.setColor(QPalette.HighlightedText, QColor(Colors.TEXT_PRIMARY))
    app.setPalette(palette)
    
    # Set font
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # Create and show window
    window = GitAutoPushLala()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
