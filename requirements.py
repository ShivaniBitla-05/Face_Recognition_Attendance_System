"""
Django Face Recognition Attendance System - Requirements
This file contains all required Python packages for the attendance system.
"""

# Core Django Framework
DJANGO = "Django==4.2.27"
ASGIREF = "asgiref==3.8.1"
SQLPARSE = "sqlparse==0.5.2"

# Image Processing and Computer Vision
PILLOW = "Pillow==11.3.0"
OPENCV = "opencv-python==4.12.0.88"
FACE_RECOGNITION = "face_recognition==1.3.0"
DLIB = "dlib==20.0.0"
FACE_RECOGNITION_MODELS = "face-recognition-models==0.3.0"

# Data Processing and Analysis
NUMPY = "numpy==2.0.2"
XLWT = "xlwt==1.3.0"
OPENPYXL = "openpyxl==3.1.5"

# Date and Time Handling
ARROW = "arrow==1.4.0"
PYTHON_DATEUTIL = "python-dateutil==2.9.0.post0"
TZDATA = "tzdata==2025.3"

# Web Framework Dependencies
URLLIB3 = "urllib3==2.2.3"
CERTIFI = "certifi==2024.8.30"
CHARSET_NORMALIZER = "charset-normalizer==3.4.0"
IDNA = "idna==3.10"

# Command Line Interface and Build Tools
CLICK = "click==8.1.8"
COLORAMA = "colorama==0.4.6"
SETUPTOOLS = "setuptools==82.0.1"
WHEEL = "wheel==0.46.3"
PACKAGING = "packaging==25.0"

# Build Dependencies (for face_recognition compilation)
CMAKE = "cmake==4.2.3"
DISTUTILS = "distutils==0.3.8"

# Security and Validation
CRYPTOGRAPHY = "cryptography==43.0.3"
BCRYPT = "bcrypt==4.2.1"

# Additional Utilities
SIX = "six==1.17.0"
TYPING_EXTENSIONS = "typing-extensions==4.12.2"

# Complete requirements list for pip install
REQUIREMENTS_LIST = [
    DJANGO,
    ASGIREF,
    SQLPARSE,
    PILLOW,
    OPENCV,
    FACE_RECOGNITION,
    DLIB,
    FACE_RECOGNITION_MODELS,
    NUMPY,
    XLWT,
    OPENPYXL,
    ARROW,
    PYTHON_DATEUTIL,
    TZDATA,
    URLLIB3,
    CERTIFI,
    CHARSET_NORMALIZER,
    IDNA,
    CLICK,
    COLORAMA,
    SETUPTOOLS,
    WHEEL,
    PACKAGING,
    CMAKE,
    DISTUTILS,
    CRYPTOGRAPHY,
    BCRYPT,
    SIX,
    TYPING_EXTENSIONS,
]

# Installation function
def install_requirements():
    """Install all requirements using pip"""
    import subprocess
    import sys
    
    print("Installing Django Face Recognition Attendance System requirements...")
    
    for requirement in REQUIREMENTS_LIST:
        print(f"Installing {requirement}...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", requirement])
            print(f"✓ {requirement} installed successfully")
        except subprocess.CalledProcessError as e:
            print(f"✗ Failed to install {requirement}: {e}")
    
    print("\nInstallation completed!")
    print("\nImportant Notes:")
    print("- face_recognition requires Visual Studio Build Tools on Windows")
    print("- Make sure cmake is in your PATH")
    print("- Restart your terminal after installation")

if __name__ == "__main__":
    install_requirements()
