# Scoliosis Detection System

A comprehensive medical imaging application for detecting and analyzing scoliosis using machine learning and computer vision techniques. This desktop application provides a complete workflow from patient authentication to medical report generation.

## ✨ Features

- **🔐 Secure Authentication**: User registration and login system with role-based access
- **🏥 Patient Management**: Complete patient database with history tracking and search
- **📊 Medical Reports**: Automated PDF report generation with patient data
- **🎨 Modern GUI**: Intuitive desktop interface with light/dark theme support
- **📈 Progress Tracking**: Patient progression monitoring over time
- **🔍 Advanced Search**: Filter and search patient records efficiently
- **💾 Data Export**: Export patient data and reports in multiple formats
- **🛡️ Data Security**: Secure SQLite database with user authentication

## Project Structure

```
├── src/                    # Source code
│   ├── gui/               # GUI components
│   ├── models/            # Machine learning models
│   ├── database/          # Database management
│   ├── auth/              # Authentication system
│   ├── reports/           # Report generation
│   └── utils/             # Utility functions
├── data/                  # Training and testing data
│   ├── training/          # Training datasets
│   └── testing/           # Testing datasets
├── assets/                # Static assets
│   ├── images/            # Application images
│   └── logos/             # Logo files
├── config/                # Configuration files
├── output/                # Generated outputs
│   ├── reports/           # Generated reports
│   └── temp/              # Temporary files
├── docs/                  # Documentation
└── tests/                 # Test files
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- Windows/Linux/macOS

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/scoliosis-detection.git
cd scoliosis-detection
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set up data directory (optional):**
```bash
mkdir data
mkdir data/training data/testing
mkdir data/training/normal data/training/scoliosis
mkdir data/testing/normal data/testing/scoliosis
```

4. **Run the application:**
```bash
python main.py
```

The application will automatically:
- Initialize the database on first run
- Open the login screen
- Create necessary directories and configuration files

> **📝 Note:** The `data/` folder is not included in the repository due to size constraints and privacy considerations. You'll need to provide your own medical imaging datasets for training and testing the scoliosis detection models.

### 🔑 Default Login Credentials

The system comes with pre-configured test users:

| Username | Role  | Description |
|----------|-------|-------------|
| `admin`  | Admin | Administrator account |
| `arbaz`  | User  | Standard user account |
| `Atharv`  | User  | Standard user account |
| `Saqib`  | User  | Standard user account |

*Note: You can register new users through the registration screen.*

## 📋 Dependencies

The application uses the following Python packages:

```
tkinter          # GUI framework (included with Python)
Pillow>=8.0.0   # Image processing
sqlite3         # Database (included with Python)
json            # Data serialization (included with Python)
datetime        # Date/time handling (included with Python)
hashlib         # Password hashing (included with Python)
subprocess      # Process management (included with Python)
threading       # Multi-threading support (included with Python)
```

## 📖 Usage Guide

### 1. **Application Startup**
```bash
python main.py
```
- The login screen opens automatically
- No need to run separate authentication scripts

### 2. **Authentication**
- **Login**: Use existing credentials or default test accounts
- **Register**: Create new user accounts through the registration screen
- **Logout**: Return to login screen from the main application

### 3. **Patient Management**
- **Add Patients**: Register new patients with complete medical information
- **Search & Filter**: Find patients using various search criteria
- **View History**: Access complete patient medical history
- **Update Records**: Modify patient information and add new entries

### 4. **Report Generation**
- **Create Reports**: Generate comprehensive medical reports
- **Export Data**: Save reports in PDF format
- **View Reports**: Access previously generated reports
- **Print Reports**: Direct printing support for medical documentation

### 5. **System Features**
- **Theme Toggle**: Switch between light and dark themes
- **Auto-refresh**: Real-time data updates across the application
- **Data Backup**: Automatic database backup and recovery
- **User Roles**: Different access levels for admin and standard users

## 🏗️ Architecture

### Application Flow
```
main.py → Login Screen → Authentication → Main GUI → Patient Management
```

### Database Schema
- **Users**: Authentication and user management
- **Patients**: Patient information and medical data
- **Reports**: Generated medical reports and history
- **Settings**: Application configuration and preferences

### Key Components
- **Authentication System**: Secure login/registration with password hashing
- **Patient Database**: SQLite-based patient data management
- **GUI Framework**: Tkinter-based desktop interface
- **Report System**: PDF generation and medical documentation
- **Theme Manager**: Dynamic UI theming support

## 🔧 Development

### Project Structure
```
├── main.py                 # Application entry point
├── launch_gui.py           # GUI launcher utility
├── src/                    # Source code
│   ├── auth/              # Authentication system
│   │   ├── login.py       # Login interface
│   │   └── registration_new.py  # User registration
│   ├── gui/               # GUI components
│   │   ├── GUI_Basic.py   # Main application interface
│   │   └── *.py           # Other GUI modules
│   ├── database/          # Database management
│   │   ├── patient_database.py   # Patient data handling
│   │   └── user_database.py      # User authentication
│   ├── reports/           # Report generation
│   ├── utils/             # Utility functions
│   └── models/            # ML models (future expansion)
├── config/                # Configuration files
│   └── users.json         # User credentials
├── assets/                # Static assets
├── data/                  # Application data
└── output/                # Generated outputs
```

### Adding New Features
1. Follow the existing module structure
2. Use relative imports within packages
3. Add fallback imports for standalone execution
4. Update the README for new functionality

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## ⚠️ Disclaimer

This software is for educational and research purposes only. It should not be used as a substitute for professional medical diagnosis or treatment. Always consult qualified healthcare professionals for medical decisions.

## 📞 Support

For questions, issues, or contributions:
- Create an issue on GitHub
- Check the documentation in the `docs/` folder
- Review the code comments for implementation details

## 🏷️ Version

Current Version: 2.0.0
- ✅ Reorganized project structure
- ✅ Enhanced authentication flow
- ✅ Improved user interface
- ✅ Better error handling
- ✅ Comprehensive documentation
