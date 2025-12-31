"""
Git Auto Push Lala - Styles & Theme Configuration
Modern dark theme with Indigo/Pink gradient accents.
"""


class Colors:
    """Application color palette."""
    
    # Primary Colors
    PRIMARY = "#6366F1"          # Indigo
    PRIMARY_DARK = "#4F46E5"     # Darker Indigo
    PRIMARY_LIGHT = "#818CF8"    # Lighter Indigo
    
    # Secondary Colors
    SECONDARY = "#EC4899"        # Pink
    SECONDARY_DARK = "#DB2777"   # Darker Pink
    
    # Background Colors
    BG_DARK = "#0F172A"          # Main background
    BG_CARD = "#1E293B"          # Card background
    BG_CARD_HOVER = "#334155"    # Card hover state
    BG_INPUT = "#1E293B"         # Input background
    
    # Text Colors
    TEXT_PRIMARY = "#F8FAFC"     # Primary text
    TEXT_SECONDARY = "#94A3B8"   # Secondary text
    TEXT_MUTED = "#64748B"       # Muted text
    
    # Status Colors
    SUCCESS = "#10B981"          # Green
    SUCCESS_DARK = "#059669"     # Darker Green
    WARNING = "#F59E0B"          # Amber
    ERROR = "#EF4444"            # Red
    INFO = "#3B82F6"             # Blue
    
    # Border Colors
    BORDER = "#334155"           # Default border
    BORDER_FOCUS = "#6366F1"     # Focus border


class Styles:
    """Application stylesheets."""
    
    @staticmethod
    def get_main_stylesheet():
        """Return the main application stylesheet."""
        return f"""
            QMainWindow {{
                background-color: {Colors.BG_DARK};
            }}
            
            QWidget {{
                font-family: 'Segoe UI', 'SF Pro Display', Arial, sans-serif;
            }}
            
            QScrollArea {{
                background-color: {Colors.BG_DARK};
                border: none;
            }}
            
            /* Modern Card Style */
            QFrame#modernCard {{
                background-color: {Colors.BG_CARD};
                border-radius: 16px;
                border: 1px solid {Colors.BORDER};
            }}
            
            /* Input Fields */
            QLineEdit#modernInput {{
                background-color: {Colors.BG_INPUT};
                color: {Colors.TEXT_PRIMARY};
                border: 2px solid {Colors.BORDER};
                border-radius: 10px;
                padding: 12px 16px;
                font-size: 14px;
                selection-background-color: {Colors.PRIMARY};
            }}
            
            QLineEdit#modernInput:focus {{
                border-color: {Colors.PRIMARY};
            }}
            
            QLineEdit#modernInput::placeholder {{
                color: {Colors.TEXT_MUTED};
            }}
            
            /* Combo Box */
            QComboBox#modernCombo {{
                background-color: {Colors.BG_INPUT};
                color: {Colors.TEXT_PRIMARY};
                border: 2px solid {Colors.BORDER};
                border-radius: 10px;
                padding: 12px 16px;
                font-size: 14px;
            }}
            
            QComboBox#modernCombo:focus {{
                border-color: {Colors.PRIMARY};
            }}
            
            QComboBox#modernCombo::drop-down {{
                border: none;
                padding-right: 16px;
            }}
            
            QComboBox#modernCombo::down-arrow {{
                image: none;
                border: none;
            }}
            
            QComboBox#modernCombo QAbstractItemView {{
                background-color: {Colors.BG_CARD};
                color: {Colors.TEXT_PRIMARY};
                border: 1px solid {Colors.BORDER};
                border-radius: 8px;
                selection-background-color: {Colors.PRIMARY};
                outline: none;
            }}
            
            /* Checkboxes */
            QCheckBox#modernCheckbox {{
                color: {Colors.TEXT_SECONDARY};
                font-size: 13px;
                spacing: 10px;
            }}
            
            QCheckBox#modernCheckbox::indicator {{
                width: 20px;
                height: 20px;
                border-radius: 6px;
                border: 2px solid {Colors.BORDER};
                background-color: {Colors.BG_INPUT};
            }}
            
            QCheckBox#modernCheckbox::indicator:hover {{
                border-color: {Colors.PRIMARY_LIGHT};
            }}
            
            QCheckBox#modernCheckbox::indicator:checked {{
                background-color: {Colors.PRIMARY};
                border-color: {Colors.PRIMARY};
            }}
            
            /* Primary Action Button */
            QPushButton#primaryActionBtn {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY}, stop:1 {Colors.SECONDARY});
                color: white;
                border: none;
                border-radius: 14px;
                font-size: 16px;
                font-weight: bold;
                letter-spacing: 1px;
            }}
            
            QPushButton#primaryActionBtn:hover {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY_DARK}, stop:1 {Colors.SECONDARY_DARK});
            }}
            
            QPushButton#primaryActionBtn:pressed {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4338CA, stop:1 #BE185D);
            }}
            
            QPushButton#primaryActionBtn:disabled {{
                background: {Colors.BG_CARD_HOVER};
                color: {Colors.TEXT_MUTED};
            }}
            
            /* Secondary Button */
            QPushButton#secondaryBtn {{
                background-color: {Colors.BG_CARD_HOVER};
                color: {Colors.TEXT_PRIMARY};
                border: 1px solid {Colors.BORDER};
                border-radius: 10px;
                padding: 12px 20px;
                font-size: 14px;
                font-weight: 600;
            }}
            
            QPushButton#secondaryBtn:hover {{
                background-color: {Colors.BORDER};
                border-color: {Colors.PRIMARY_LIGHT};
            }}
            
            /* Icon Button */
            QPushButton#iconBtn {{
                background-color: {Colors.BG_CARD_HOVER};
                color: {Colors.TEXT_PRIMARY};
                border: 1px solid {Colors.BORDER};
                border-radius: 10px;
                font-size: 16px;
            }}
            
            QPushButton#iconBtn:hover {{
                background-color: {Colors.BORDER};
            }}
            
            QPushButton#iconBtn:checked {{
                background-color: {Colors.PRIMARY};
                border-color: {Colors.PRIMARY};
            }}
            
            /* Text Button */
            QPushButton#textBtn {{
                background-color: transparent;
                color: {Colors.TEXT_MUTED};
                border: none;
                font-size: 13px;
                padding: 8px;
            }}
            
            QPushButton#textBtn:hover {{
                color: {Colors.TEXT_PRIMARY};
            }}
            
            /* Log Output */
            QTextEdit#logOutput {{
                background-color: {Colors.BG_DARK};
                color: {Colors.TEXT_SECONDARY};
                border: 2px solid {Colors.BORDER};
                border-radius: 10px;
                padding: 12px;
                font-family: 'Consolas', 'SF Mono', 'Monaco', monospace;
                font-size: 12px;
                selection-background-color: {Colors.PRIMARY};
            }}
            
            /* Progress Bar */
            QProgressBar {{
                background-color: {Colors.BG_CARD_HOVER};
                border: none;
                border-radius: 4px;
                text-align: center;
            }}
            
            QProgressBar::chunk {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY}, stop:1 {Colors.SECONDARY});
                border-radius: 4px;
            }}
            
            /* Scrollbar */
            QScrollBar:vertical {{
                background-color: {Colors.BG_DARK};
                width: 10px;
                border-radius: 5px;
                margin: 0;
            }}
            
            QScrollBar::handle:vertical {{
                background-color: {Colors.BG_CARD_HOVER};
                border-radius: 5px;
                min-height: 30px;
            }}
            
            QScrollBar::handle:vertical:hover {{
                background-color: {Colors.BORDER};
            }}
            
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
            
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
                background: none;
            }}
            
            /* Tooltips */
            QToolTip {{
                background-color: {Colors.BG_CARD};
                color: {Colors.TEXT_PRIMARY};
                border: 1px solid {Colors.BORDER};
                border-radius: 6px;
                padding: 8px 12px;
                font-size: 12px;
            }}
        """
    
    @staticmethod
    def get_dialog_stylesheet():
        """Return the dialog stylesheet."""
        return f"""
            QFrame#dialogContainer {{
                background-color: {Colors.BG_CARD};
                border-radius: 16px;
                border: 1px solid {Colors.BORDER};
            }}
            
            QPushButton#primaryBtn {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY}, stop:1 {Colors.SECONDARY});
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px 32px;
                font-size: 14px;
                font-weight: bold;
                min-width: 120px;
            }}
            
            QPushButton#primaryBtn:hover {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY_DARK}, stop:1 {Colors.SECONDARY_DARK});
            }}
            
            QPushButton#secondaryBtn {{
                background-color: {Colors.BG_CARD_HOVER};
                color: {Colors.TEXT_PRIMARY};
                border: 1px solid {Colors.BORDER};
                border-radius: 8px;
                padding: 12px 32px;
                font-size: 14px;
                font-weight: bold;
                min-width: 120px;
            }}
            
            QPushButton#secondaryBtn:hover {{
                background-color: {Colors.BORDER};
            }}
        """
