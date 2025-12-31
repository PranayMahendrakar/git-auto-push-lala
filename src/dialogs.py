"""
Git Auto Push Lala - Custom Dialogs
Modern styled dialog windows.
"""

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QGraphicsDropShadowEffect
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor

from .styles import Colors, Styles


class ModernDialog(QDialog):
    """
    A modern styled dialog with icon, title, message, and buttons.
    
    Dialog types:
        - "success": Green checkmark
        - "error": Red X
        - "warning": Yellow warning
        - "info": Blue info
        - "question": Purple question (with Yes/No buttons)
    
    Usage:
        dialog = ModernDialog(
            parent=self,
            title="Success!",
            message="Operation completed successfully.",
            dialog_type="success"
        )
        result = dialog.exec()  # Returns QDialog.Accepted or QDialog.Rejected
    """
    
    # Icon and color mapping for each dialog type
    DIALOG_TYPES = {
        "success": ("✓", Colors.SUCCESS),
        "error": ("✕", Colors.ERROR),
        "warning": ("⚠", Colors.WARNING),
        "info": ("ℹ", Colors.INFO),
        "question": ("?", Colors.PRIMARY)
    }
    
    def __init__(self, parent=None, title="", message="", dialog_type="info"):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setModal(True)
        self.setMinimumWidth(420)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        self._dialog_type = dialog_type
        self._setup_ui(title, message)
    
    def _setup_ui(self, title, message):
        """Set up the dialog UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Main container
        container = QFrame()
        container.setObjectName("dialogContainer")
        container_layout = QVBoxLayout(container)
        container_layout.setSpacing(20)
        container_layout.setContentsMargins(30, 30, 30, 30)
        
        # Icon
        self._add_icon(container_layout)
        
        # Title
        self._add_title(container_layout, title)
        
        # Message
        self._add_message(container_layout, message)
        
        # Buttons
        self._add_buttons(container_layout)
        
        # Apply styles
        container.setStyleSheet(Styles.get_dialog_stylesheet())
        
        # Add shadow effect
        self._add_shadow(container)
        
        layout.addWidget(container)
    
    def _add_icon(self, layout):
        """Add the icon circle."""
        icon_text, icon_color = self.DIALOG_TYPES.get(
            self._dialog_type, 
            ("ℹ", Colors.INFO)
        )
        
        icon_label = QLabel(icon_text)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setFixedSize(70, 70)
        icon_label.setStyleSheet(f"""
            QLabel {{
                background-color: {icon_color};
                color: white;
                border-radius: 35px;
                font-size: 32px;
                font-weight: bold;
            }}
        """)
        
        icon_container = QHBoxLayout()
        icon_container.addStretch()
        icon_container.addWidget(icon_label)
        icon_container.addStretch()
        layout.addLayout(icon_container)
    
    def _add_title(self, layout, title):
        """Add the title label."""
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet(f"""
            QLabel {{
                color: {Colors.TEXT_PRIMARY};
                font-size: 20px;
                font-weight: bold;
            }}
        """)
        layout.addWidget(title_label)
    
    def _add_message(self, layout, message):
        """Add the message label."""
        msg_label = QLabel(message)
        msg_label.setAlignment(Qt.AlignCenter)
        msg_label.setWordWrap(True)
        msg_label.setStyleSheet(f"""
            QLabel {{
                color: {Colors.TEXT_SECONDARY};
                font-size: 14px;
                line-height: 1.5;
            }}
        """)
        layout.addWidget(msg_label)
    
    def _add_buttons(self, layout):
        """Add the dialog buttons."""
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(12)
        
        if self._dialog_type == "question":
            # Cancel button
            cancel_btn = QPushButton("Cancel")
            cancel_btn.setObjectName("secondaryBtn")
            cancel_btn.setCursor(Qt.PointingHandCursor)
            cancel_btn.clicked.connect(self.reject)
            btn_layout.addWidget(cancel_btn)
            
            # Confirm button
            confirm_btn = QPushButton("Yes, Continue")
            confirm_btn.setObjectName("primaryBtn")
            confirm_btn.setCursor(Qt.PointingHandCursor)
            confirm_btn.clicked.connect(self.accept)
            btn_layout.addWidget(confirm_btn)
        else:
            # Single OK button, centered
            btn_layout.addStretch()
            
            ok_btn = QPushButton("OK")
            ok_btn.setObjectName("primaryBtn")
            ok_btn.setCursor(Qt.PointingHandCursor)
            ok_btn.clicked.connect(self.accept)
            ok_btn.setDefault(True)
            btn_layout.addWidget(ok_btn)
            
            btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
    
    def _add_shadow(self, widget):
        """Add drop shadow to the widget."""
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setColor(QColor(0, 0, 0, 100))
        shadow.setOffset(0, 10)
        widget.setGraphicsEffect(shadow)


def show_success(parent, title, message):
    """Show a success dialog."""
    dialog = ModernDialog(parent, title, message, "success")
    return dialog.exec() == QDialog.Accepted


def show_error(parent, title, message):
    """Show an error dialog."""
    dialog = ModernDialog(parent, title, message, "error")
    return dialog.exec() == QDialog.Accepted


def show_warning(parent, title, message):
    """Show a warning dialog."""
    dialog = ModernDialog(parent, title, message, "warning")
    return dialog.exec() == QDialog.Accepted


def show_info(parent, title, message):
    """Show an info dialog."""
    dialog = ModernDialog(parent, title, message, "info")
    return dialog.exec() == QDialog.Accepted


def show_question(parent, title, message):
    """Show a question dialog with Yes/No buttons."""
    dialog = ModernDialog(parent, title, message, "question")
    return dialog.exec() == QDialog.Accepted
