# Project Structure Documentation

## Overview

This document describes the organized structure of the Scoliosis Detection System project, designed for optimal GitHub repository management and development workflow.

## Directory Structure

```
scoliosis-detection/
├── README.md                 # Main project documentation
├── LICENSE                   # MIT License
├── main.py                   # Application entry point
├── requirements.txt          # Production dependencies
├── requirements-dev.txt      # Development dependencies
├── requirements_model.txt    # Model-specific dependencies
├── pyproject.toml           # Python project configuration
├── .gitignore               # Git ignore rules
│
├── src/                     # Source code
│   ├── __init__.py
│   ├── gui/                 # User interface components
│   │   ├── __init__.py
│   │   ├── GUI_Basic.py     # Main application GUI
│   │   ├── patient_history_page.py
│   │   ├── patient_history_viewer.py
│   │   ├── report_viewer.py
│   │   └── view_reports.py
│   │
│   ├── models/              # Machine learning models
│   │   ├── __init__.py
│   │   ├── CNNModel1.py     # Primary CNN model
│   │   └── model_CNN.py     # Alternative CNN implementation
│   │
│   ├── database/            # Database management
│   │   ├── __init__.py
│   │   ├── initialize_db.py # Database initialization
│   │   ├── patient_database.py
│   │   ├── patient_history.py
│   │   ├── user_database.py
│   │   ├── evaluation.db
│   │   ├── evaluation_backup.db
│   │   ├── patient_data.db
│   │   └── test.db
│   │
│   ├── auth/                # Authentication system
│   │   ├── __init__.py
│   │   ├── auth_system.py
│   │   ├── login.py
│   │   └── registration_new.py
│   │
│   ├── reports/             # Report generation
│   │   ├── __init__.py
│   │   ├── report_generator.py
│   │   └── report_system.py
│   │
│   └── utils/               # Utility functions
│       ├── __init__.py
│       ├── auto_refresh.py
│       ├── progression_tracking.py
│       ├── theme_manager.py
│       └── theme_toggle.py
│
├── data/                    # Training and testing data
│   ├── training/
│   │   ├── scoliosis/       # Scoliosis X-ray images
│   │   └── normal/          # Normal X-ray images
│   └── testing/
│       ├── scoliosis/       # Test scoliosis images
│       ├── normal/          # Test normal images
│       ├── test_set/        # Additional test data
│       └── *.png            # Individual test images
│
├── assets/                  # Static assets
│   ├── images/              # Application images
│   │   ├── 1.jpg
│   │   ├── 12.png
│   │   ├── B1.jpg
│   │   ├── k1.jpg
│   │   ├── k3.png
│   │   ├── l9.png
│   │   ├── reg.png
│   │   └── test_image.jpg
│   └── logos/               # Logo files
│       └── logo.png
│
├── config/                  # Configuration files
│   ├── theme_config.json    # UI theme configuration
│   └── users.json          # User data (auto-generated)
│
├── output/                  # Generated outputs
│   ├── reports/            # Generated medical reports
│   │   ├── *.pdf
│   │   ├── *.html
│   │   └── *.png
│   └── temp/               # Temporary files
│       └── .gitkeep
│
├── docs/                   # Documentation
│   ├── SETUP.md           # Installation and setup guide
│   ├── API.md             # API documentation
│   └── STRUCTURE.md       # This file
│
└── tests/                  # Test files
    └── .gitkeep
```

## Key Features of This Structure

### 1. **Separation of Concerns**
- Source code is organized by functionality (GUI, models, database, etc.)
- Data is separated from code
- Configuration files are centralized
- Documentation is in a dedicated directory

### 2. **GitHub Best Practices**
- Comprehensive README.md with project overview
- Proper .gitignore for Python projects
- LICENSE file for open source compliance
- Clear directory structure for easy navigation

### 3. **Development Workflow**
- Separate requirements files for production and development
- Python package structure with __init__.py files
- Centralized entry point (main.py)
- Organized test directory

### 4. **Data Management**
- Training and testing data in separate directories
- Clear categorization (scoliosis vs normal)
- Output directory for generated files
- Asset management for static files

### 5. **Configuration Management**
- Centralized configuration files
- Theme and user settings separated
- Environment-specific configurations possible

## Benefits

1. **Maintainability**: Clear organization makes code easier to maintain
2. **Scalability**: Structure supports project growth
3. **Collaboration**: Easy for team members to understand and contribute
4. **Deployment**: Clear separation of code, data, and configuration
5. **Version Control**: Proper .gitignore prevents unnecessary files in repository

## Next Steps

1. Update import statements in source files to reflect new structure
2. Test application functionality with new organization
3. Add unit tests in the tests/ directory
4. Consider adding CI/CD configuration files
5. Add more comprehensive documentation as needed

## Notes

- Database files are currently in src/database/ but could be moved to a separate data/databases/ directory if preferred
- Large model files should be stored using Git LFS or external storage
- Consider adding environment-specific configuration files for different deployment scenarios
