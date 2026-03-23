# This is a temporary file to fix the today_attendance issue
import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'attendance_system.settings')
django.setup()

from django.utils import timezone
from face_detect.models import UserProfile, Attendance
from django.contrib.auth.models import User

# Get current user (for testing purposes, get the first user)
user = User.objects.first()
print(f"Checking attendance for user: {user.username}")

# Get user profile
try:
    user_profile = UserProfile.objects.get(user=user)
    print(f"User profile found: {user_profile.name}")
    
    # Get today's date using timezone.now() for timezone awareness
    today = timezone.now().date()
    print(f"Today's date: {today}")
    
    # Check if there's an attendance record for today
    today_attendance = Attendance.objects.filter(user=user_profile, timestamp__date=today).exists()
    print(f"Today's attendance exists: {today_attendance}")
    
    # Get all attendance records for today to verify
    today_records = Attendance.objects.filter(user=user_profile, timestamp__date=today)
    print(f"Number of attendance records for today: {today_records.count()}")
    
    for record in today_records:
        print(f"Record timestamp: {record.timestamp}, type: {record.attendance_type}")
    
except UserProfile.DoesNotExist:
    print("User profile not found")
