# Scoliosis Detection System - Setup Guide

## 🎯 Quick Setup (Recommended)

### Prerequisites
- **Python 3.9+** (Download from [python.org](https://python.org))
- **Git** (Optional, for cloning)

### One-Command Setup
```bash
# Clone and run
git clone https://github.com/yourusername/scoliosis-detection.git
cd scoliosis-detection
pip install -r requirements.txt
python main.py
```

The application will automatically:
- ✅ Initialize the database
- ✅ Create necessary directories
- ✅ Set up configuration files
- ✅ Open the login screen

## 🔧 Detailed Installation

### 1. Get the Code
```bash
git clone https://github.com/yourusername/scoliosis-detection.git
cd scoliosis-detection
```

### 2. Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv scoliosis_env

# Activate virtual environment
# Windows:
scoliosis_env\Scripts\activate
# macOS/Linux:
source scoliosis_env/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Launch Application
```bash
python main.py
```

**That's it!** The application handles all initialization automatically.

## 🔑 First Time Login

### Default Test Accounts
| Username | Password | Role  |
|----------|----------|-------|
| `admin`  | *default* | Admin |
| `arbaz`  | *default* | User  |
| `shiva`  | *default* | User  |
| `Saqib`  | *default* | User  |

### Create New Account
1. Click "Register" on the login screen
2. Fill in your details
3. Login with your new credentials

## 🛠️ Troubleshooting

### ❌ Common Issues & Solutions

#### "Module not found" errors
```bash
# Make sure you're in the right directory
cd scoliosis-detection
# Reinstall dependencies
pip install -r requirements.txt
```

#### "Permission denied" errors
```bash
# On Windows, run as administrator
# On macOS/Linux, check file permissions
chmod +x main.py
```

#### GUI doesn't open
```bash
# Install tkinter (Linux only)
sudo apt-get install python3-tk

# Check Python version
python --version  # Should be 3.9+
```

#### Database errors
- The app creates databases automatically
- If issues persist, delete `*.db` files and restart

### 🖥️ Platform-Specific Notes

#### Windows
- ✅ Works out of the box with Python from python.org
- ⚠️ May need Visual C++ redistributables for some packages

#### macOS
- ✅ Works with system Python or Homebrew Python
- ⚠️ May need Xcode command line tools: `xcode-select --install`

#### Linux (Ubuntu/Debian)
```bash
# Install required system packages
sudo apt-get update
sudo apt-get install python3-tk python3-pip python3-venv
```

## 🚀 Application Flow

```
1. Run: python main.py
   ↓
2. Login screen opens
   ↓
3. Enter credentials or register
   ↓
4. Main application opens
   ↓
5. Start managing patients and generating reports
```

## 📁 Directory Structure After Setup

```
scoliosis-detection/
├── main.py                    # ← Start here
├── launch_gui.py              # GUI launcher
├── config/
│   ├── users.json            # User accounts (auto-created)
│   └── theme_config.json     # UI settings
├── src/                      # Source code
├── assets/                   # Images and logos
├── data/                     # Patient data
├── output/                   # Generated reports
└── *.db                      # Database files (auto-created)
```

## 🎯 Next Steps

1. **Start the app**: `python main.py`
2. **Login**: Use test accounts or register new user
3. **Add patients**: Start with sample patient data
4. **Generate reports**: Create your first medical report
5. **Explore features**: Try different themes and settings

## 📚 Additional Resources

- **Main Documentation**: See `README.md`
- **API Documentation**: Check `docs/API.md`
- **Project Structure**: Review `docs/STRUCTURE.md`

## 🆘 Getting Help

If you encounter issues:
1. Check this troubleshooting guide
2. Review error messages carefully
3. Ensure all prerequisites are met
4. Create an issue on GitHub with error details
