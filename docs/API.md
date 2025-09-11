# API Documentation

## Core Modules

### GUI Components (`src/gui/`)

#### GUI_Basic.py
Main application interface with image upload, analysis, and display functionality.

**Key Functions:**
- `analyze_xray(image_path)`: Analyzes X-ray images for scoliosis detection
- `upload_image()`: Handles image file selection and upload
- `display_results()`: Shows analysis results in the GUI

#### Patient History Viewer (`src/gui/patient_history_viewer.py`)
Interface for viewing patient history and progression tracking.

#### Report Viewer (`src/gui/report_viewer.py`)
Interface for displaying generated medical reports.

### Database Management (`src/database/`)

#### patient_database.py
Manages patient data storage and retrieval.

**Key Functions:**
- `get_db_instance()`: Returns database connection instance
- `add_patient(patient_data)`: Adds new patient to database
- `get_patient_history(patient_id)`: Retrieves patient medical history

#### user_database.py
Handles user authentication and account management.

**Key Functions:**
- `set_current_user(user_data)`: Sets the current logged-in user
- `get_current_user()`: Returns current user information
- `validate_user(username, password)`: Validates user credentials

### Machine Learning Models (`src/models/`)

#### CNNModel1.py
Primary CNN model for scoliosis detection.

**Key Functions:**
- `load_model()`: Loads the trained CNN model
- `predict(image)`: Makes predictions on X-ray images
- `preprocess_image(image_path)`: Prepares images for model input

#### model_CNN.py
Alternative CNN implementation and model utilities.

### Authentication System (`src/auth/`)

#### auth_system.py
Core authentication functionality.

#### login.py
Login interface and validation.

#### registration_new.py
User registration interface and account creation.

### Report Generation (`src/reports/`)

#### report_generator.py
Generates medical reports from analysis results.

**Key Functions:**
- `generate_report(patient_data, analysis_results)`: Creates comprehensive medical reports
- `export_pdf(report_data)`: Exports reports to PDF format

#### report_system.py
Report management and storage system.

### Utility Functions (`src/utils/`)

#### theme_manager.py
Manages application themes and UI styling.

#### auto_refresh.py
Handles automatic data refresh and updates.

#### progression_tracking.py
Tracks patient progression over time.

## Data Structures

### Patient Data
```python
{
    "patient_id": "string",
    "name": "string",
    "age": "integer",
    "gender": "string",
    "medical_history": "string",
    "images": ["list of image paths"],
    "analysis_results": ["list of analysis results"]
}
```

### Analysis Results
```python
{
    "image_path": "string",
    "prediction": "string",
    "confidence": "float",
    "cobb_angle": "float",
    "severity": "string",
    "timestamp": "datetime"
}
```

### Report Data
```python
{
    "patient_id": "string",
    "report_id": "string",
    "generated_date": "datetime",
    "analysis_summary": "string",
    "recommendations": "string",
    "images": ["list of analyzed images"]
}
```

## Configuration

### Theme Configuration
Located in `config/theme_config.json`:
```json
{
    "default_theme": "light",
    "themes": {
        "light": {
            "bg_color": "#ffffff",
            "fg_color": "#000000"
        },
        "dark": {
            "bg_color": "#2b2b2b",
            "fg_color": "#ffffff"
        }
    }
}
```

## Error Handling

The application implements comprehensive error handling:

- **Database Errors**: Handled with rollback and user notification
- **File I/O Errors**: Graceful handling of missing or corrupted files
- **Model Errors**: Fallback mechanisms for model loading failures
- **GUI Errors**: User-friendly error messages and recovery options

## Extending the Application

### Adding New Models
1. Create new model file in `src/models/`
2. Implement required interface methods
3. Update model selection in main application

### Adding New Report Types
1. Create new report generator in `src/reports/`
2. Implement report generation logic
3. Update report selection interface

### Adding New Themes
1. Update `config/theme_config.json`
2. Add theme-specific styling
3. Update theme manager if needed
