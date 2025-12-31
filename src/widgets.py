"""
Git Auto Push Lala - Custom Widgets
Reusable UI components with modern styling.
"""

from PySide6.QtWidgets import (
    QFrame, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QCheckBox, QGraphicsDropShadowEffect
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor

from .styles import Colors


class ModernCard(QFrame):
    """
    A modern styled card container with optional title and icon.
    
    Usage:
        card = ModernCard("Settings", "⚙️")
        card.addWidget(some_widget)
        card.addLayout(some_layout)
    """
    
    def __init__(self, title="", icon="", parent=None):
        super().__init__(parent)
        self.setObjectName("modernCard")
        
        self._layout = QVBoxLayout(self)
        self._layout.setSpacing(16)
        self._layout.setContentsMargins(24, 20, 24, 24)
        
        if title:
            self._create_header(title, icon)
        
        # Add subtle shadow effect
        self._add_shadow()
    
    def _create_header(self, title, icon):
        """Create the card header with icon and title."""
        header = QHBoxLayout()
        header.setSpacing(10)
        
        if icon:
            icon_label = QLabel(icon)
            icon_label.setStyleSheet(f"""
                font-size: 18px;
                color: {Colors.PRIMARY_LIGHT};
            """)
            header.addWidget(icon_label)
        
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            color: {Colors.TEXT_PRIMARY};
            font-size: 16px;
            font-weight: bold;
        """)
        header.addWidget(title_label)
        header.addStretch()
        
        self._layout.addLayout(header)
    
    def _add_shadow(self):
        """Add a subtle drop shadow to the card."""
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 40))
        shadow.setOffset(0, 4)
        self.setGraphicsEffect(shadow)
    
    def addWidget(self, widget):
        """Add a widget to the card layout."""
        self._layout.addWidget(widget)
    
    def addLayout(self, layout):
        """Add a layout to the card layout."""
        self._layout.addLayout(layout)
    
    def addSpacing(self, spacing):
        """Add spacing to the card layout."""
        self._layout.addSpacing(spacing)
    
    def addStretch(self, stretch=0):
        """Add stretch to the card layout."""
        self._layout.addStretch(stretch)


class ModernInput(QLineEdit):
    """
    A modern styled input field.
    
    Usage:
        input = ModernInput("Enter your name...")
        input.setText("John")
    """
    
    def __init__(self, placeholder="", parent=None):
        super().__init__(parent)
        self.setObjectName("modernInput")
        self.setPlaceholderText(placeholder)


class ModernCheckbox(QCheckBox):
    """
    A modern styled checkbox.
    
    Usage:
        checkbox = ModernCheckbox("Enable feature")
        checkbox.setChecked(True)
    """
    
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setObjectName("modernCheckbox")


class ModernLabel(QLabel):
    """
    A styled label for form fields.
    
    Usage:
        label = ModernLabel("Username:")
    """
    
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setStyleSheet(f"""
            color: {Colors.TEXT_SECONDARY};
            font-size: 13px;
            font-weight: 500;
        """)


class StatusLabel(QLabel):
    """
    A label that displays status with appropriate coloring.
    
    Usage:
        status = StatusLabel()
        status.set_success("Operation completed!")
        status.set_error("Something went wrong")
    """
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAlignment(Qt.AlignCenter)
        self._base_style = "font-size: 14px; font-weight: bold;"
    
    def set_success(self, text):
        """Set success status."""
        self.setText(f"✅ {text}")
        self.setStyleSheet(f"{self._base_style} color: {Colors.SUCCESS};")
    
    def set_error(self, text):
        """Set error status."""
        self.setText(f"❌ {text}")
        self.setStyleSheet(f"{self._base_style} color: {Colors.ERROR};")
    
    def set_warning(self, text):
        """Set warning status."""
        self.setText(f"⚠️ {text}")
        self.setStyleSheet(f"{self._base_style} color: {Colors.WARNING};")
    
    def set_info(self, text):
        """Set info status."""
        self.setText(text)
        self.setStyleSheet(f"{self._base_style} color: {Colors.TEXT_SECONDARY};")
    
    def clear_status(self):
        """Clear the status."""
        self.setText("")
