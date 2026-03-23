# Django Attendance System Installation Guide

## Prerequisites

1. Python 3.9+
2. pip package manager
3. Git (to clone the repository)

## Quick Installation

### 1. Install basic dependencies
```bash
pip install -r requirements.txt
```

### 2. Face Recognition Setup (Important!)

The `face_recognition` package requires special setup on Windows:

#### Option A: Install Visual Studio Build Tools
1. Download Visual Studio Build Tools from Microsoft
2. Install "C++ build tools" workload
3. Then install face_recognition:
```bash
pip install face_recognition
```

#### Option B: Use pre-compiled wheels (Recommended for Windows)
1. Install cmake first:
```bash
pip install cmake
```
2. Add cmake to PATH or use:
```powershell
$env:PATH = $env:PATH + ";C:\Users\YOUR_USERNAME\AppData\Local\Programs\Python\Python39\Scripts"
```
3. Install face_recognition:
```bash
pip install face_recognition
```

#### Option C: Alternative (if face_recognition fails)
If face_recognition installation fails, you can:
1. Run the server without face recognition (temporarily commented out)
2. Use OpenCV's built-in face detection instead
3. Or use conda environment: `conda install -c conda-forge face_recognition`

## Running the Application

1. Navigate to the project directory:
```bash
cd attendance_system
```

2. Run migrations:
```bash
python manage.py migrate
```

3. Start the development server:
```bash
python manage.py runserver
```

4. Open your browser and go to: `http://127.0.0.1:8000`

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError: No module named 'xlwt'**
   ```bash
   pip install xlwt
   ```

2. **ModuleNotFoundError: No module named 'arrow'**
   ```bash
   pip install arrow
   ```

3. **ModuleNotFoundError: No module named 'face_recognition'**
   - Follow the Face Recognition Setup steps above
   - Ensure cmake is installed and in PATH
   - Install Visual Studio Build Tools if needed

4. **CMake not found**
   ```bash
   pip install cmake
   # Add to PATH (Windows)
   $env:PATH = $env:PATH + ";C:\Users\YOUR_USERNAME\AppData\Local\Programs\Python\Python39\Scripts"
   ```

### Camera Issues

If camera doesn't work:
1. Check if camera is being used by another application
2. Ensure camera drivers are installed
3. Try restarting the application
4. Check browser permissions for camera access

## Features

- User registration with face capture
- Face recognition-based attendance marking
- Admin dashboard for attendance reports
- Export attendance data to Excel
- Real-time camera feed processing

## Default Credentials

After first setup, you can create an admin user:
```bash
python manage.py createsuperuser
```

Or register through the web interface at `/register/`.
