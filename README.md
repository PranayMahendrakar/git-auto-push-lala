# 🚀 Git Auto Push Lala

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![PySide6](https://img.shields.io/badge/PySide6-6.5+-orange.svg)
![License](https://img.shields.io/badge/license-MIT-purple.svg)

**Create GitHub repositories & push your code in ONE click!**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Screenshots](#-screenshots) • [Configuration](#-configuration)

</div>

---

## ✨ Features

### 🎯 One-Click Workflow
- **Auto-create GitHub repository** using GitHub API
- **Auto-generate repo name** from folder name
- **Initialize, commit, and push** in a single click
- No more typing 6-7 git commands manually!

### 🎨 Modern UI Design
- Beautiful **dark theme** with Indigo/Pink gradients
- **Custom styled dialogs** (not default OS popups)
- Smooth **rounded corners** and **shadows**
- Professional **card-based layout**
- **Responsive** design with scroll support

### 🔐 Security
- Token stored **securely** on your local machine
- Password visibility toggle
- No tokens hardcoded or stored in files

### ⚙️ Flexible Options
- Create **public or private** repositories
- **Force push** option with confirmation
- **Remove existing .git** for fresh start
- Choose your **branch name** (main/master/develop)
- Auto-create **README.md** for empty folders

---

## 📦 Installation

### Prerequisites
- **Python 3.8+**
- **Git** installed and in PATH
- **GitHub account** with Personal Access Token

### Quick Install

```bash
# Clone or download this repository
cd git_auto_push_lala

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

### Create GitHub Token

1. Go to [GitHub Settings → Tokens](https://github.com/settings/tokens)
2. Click **"Generate new token (classic)"**
3. Select scope: ✅ **repo** (Full control of private repositories)
4. Click **Generate token**
5. Copy and paste into the app

---

## 🚀 Usage

### Basic Workflow

1. **Enter your GitHub username** (saved automatically)
2. **Paste your GitHub token** (can be saved securely)
3. **Select your project folder** using Browse button
4. **Review settings** (repo name, description, branch)
5. **Click "PUSH TO GITHUB"** 🚀

That's it! The app will:
- Create the repository on GitHub
- Initialize git locally
- Add all files
- Commit with your message
- Push to GitHub

### Command Line

```bash
# Run directly
python main.py

# Or as module
python -m git_auto_push_lala
```

---

## 📸 Screenshots

### Main Interface
```
┌─────────────────────────────────────────────────┐
│  🚀 Git Auto Push                               │
│     Lala Edition                         v1.0.0 │
│                                                 │
│  ┌─ 👤 GitHub Account ─────────────────────┐   │
│  │  Username: [PranayMahendrakar        ]  │   │
│  │  Token:    [••••••••••••••••••••] 👁   │   │
│  │  ☑ Remember token securely              │   │
│  └─────────────────────────────────────────┘   │
│                                                 │
│  ┌─ 📁 Project Folder ─────────────────────┐   │
│  │  [C:/Projects/my-awesome-app    ] Browse│   │
│  └─────────────────────────────────────────┘   │
│                                                 │
│  ┌─ 📦 Repository Settings ────────────────┐   │
│  │  Repo Name:   [my-awesome-app        ]  │   │
│  │  🔗 https://github.com/user/my-app      │   │
│  │  Description: [My awesome application]  │   │
│  │  Branch:      [main              ▼]     │   │
│  │  Commit:      [Initial commit        ]  │   │
│  │  ☐ Make repository private              │   │
│  └─────────────────────────────────────────┘   │
│                                                 │
│  ┌────────────────────────────────────────┐    │
│  │      🚀  PUSH TO GITHUB                │    │
│  └────────────────────────────────────────┘    │
│                                                 │
│  Step 5/8: Committing changes                  │
│  ████████████████░░░░░░░░░                     │
│                                                 │
│  ┌─ 📋 Output Log ─────────────────────────┐   │
│  │  ● Creating GitHub Repository...        │   │
│  │    ✓ Created: https://github.com/...    │   │
│  │  ● Initializing repository...           │   │
│  │    Initialized empty Git repository     │   │
│  └─────────────────────────────────────────┘   │
└─────────────────────────────────────────────────┘
```

---

## ⚙️ Configuration

### Settings Location

Settings are stored using Qt's QSettings:

| Platform | Location |
|----------|----------|
| Windows  | Registry: `HKEY_CURRENT_USER\Software\GitAutoPushLala` |
| macOS    | `~/Library/Preferences/com.gitautopushlala.pro.plist` |
| Linux    | `~/.config/GitAutoPushLala/Pro.conf` |

### Stored Settings

- `username` - Your GitHub username
- `token` - GitHub token (if "Remember" is checked)

---

## 📁 Project Structure

```
git_auto_push_lala/
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── README.md              # This file
├── LICENSE                # MIT License
├── setup.py               # Package setup
├── .gitignore            # Git ignore rules
│
├── src/                   # Source code
│   ├── __init__.py       # Package init
│   ├── app.py            # Main application
│   ├── worker.py         # Git worker thread
│   ├── dialogs.py        # Custom dialogs
│   ├── widgets.py        # Custom widgets
│   ├── styles.py         # Theme & colors
│   └── utils.py          # Utility functions
│
├── resources/            # Assets
│   └── (icons, images)
│
└── scripts/              # Build scripts
    ├── build_exe.bat     # Windows executable
    └── build_exe.sh      # Linux/macOS build
```

---

## 🛠️ Development

### Building Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Build for Windows
pyinstaller --onefile --windowed --name "GitAutoPushLala" main.py

# Or use the build script
scripts/build_exe.bat
```

### Running Tests

```bash
# Run with Python
python -m pytest tests/
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**PranayMahendrakar**

- GitHub: [@PranayMahendrakar](https://github.com/PranayMahendrakar)

---

## 🙏 Acknowledgments

- Built with [PySide6](https://wiki.qt.io/Qt_for_Python) (Qt for Python)
- Icons from Unicode Emoji
- Inspired by the need to automate repetitive git commands

---

<div align="center">

**⭐ Star this repo if you find it useful!**

Made with ❤️ by PranayMahendrakar

</div>
