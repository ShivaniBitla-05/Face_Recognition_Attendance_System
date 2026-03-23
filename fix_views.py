import os
import django
import fileinput
import re

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'attendance_system.settings')
django.setup()

# Path to views.py
views_file = 'face_detect/views.py'

# Replacements to make
replacements = [
    (r'today = datetime\.now\(\)\.date\(\)', 'today = timezone.now().date()'),
]

# Perform the replacements
with fileinput.FileInput(views_file, inplace=True, backup='.bak') as file:
    for line in file:
        for old, new in replacements:
            line = re.sub(old, new, line)
        print(line, end='')

print("Fixed the datetime issue in views.py")
