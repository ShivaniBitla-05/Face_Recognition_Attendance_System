import re
import fileinput
import sys
import os

def fix_attendance_rate():
    file_path = 'c:/Users/Rakesh/Downloads/face_attendance/facial_based_attendance_system/attendance_system/face_detect/views.py'
    
    # Read the file content
    with open(file_path, 'r') as file:
        content = file.read()
    
    # Find the student_dashboard function that starts at line 1120
    pattern = r'@login_required\(login_url=\'login\'\)\s*def student_dashboard\(request\):.*?# Calculate attendance percentage \(assuming one attendance per day\).*?days_since_registration = 0\s*attendance_percentage = 0'
    
    # Prepare the replacement code
    replacement = """@login_required(login_url='login')
def student_dashboard(request):
    # Get the current user
    user = request.user
    
    try:
        # Get the user profile for the current user
        user_profile = UserProfile.objects.get(user=user)
        
        # Get attendance records for this user
        attendance_records = Attendance.objects.filter(user=user_profile).order_by('-timestamp')
        
        # Get attendance statistics by date for this user
        attendance_by_date_raw = Attendance.objects.filter(user=user_profile).extra(
            select={'date': "DATE(timestamp)"}
        ).values('date').annotate(count=Count('id')).order_by('-date')[:30]  # Last 30 days
        
        # Convert date objects to formatted strings for template use
        attendance_by_date = []
        for day in attendance_by_date_raw:
            if day['date']:
                date_str = day['date'].strftime('%Y-%m-%d') if hasattr(day['date'], 'strftime') else str(day['date'])
                attendance_by_date.append({
                    'date': day['date'],
                    'date_str': date_str,
                    'count': day['count']
                })
        
        # Get total attendance count
        attendance_count = attendance_records.count()
        
        # Get today's attendance
        today = timezone.now().date()
        today_attendance = attendance_records.filter(timestamp__date=today).exists()
        
        # Get the last 7 days of attendance
        last_7_days = []
        for i in range(7):
            day = today - timezone.timedelta(days=i)
            attended = attendance_records.filter(timestamp__date=day).exists()
            last_7_days.append({
                'date': day.strftime('%Y-%m-%d'),
                'day_name': day.strftime('%A'),
                'attended': attended
            })
        
        # Calculate MONTHLY attendance percentage
        current_month = today.month
        current_year = today.year
        
        # Get the first day of the current month
        first_day_of_month = timezone.datetime(current_year, current_month, 1).date()
        
        # Get the number of days in the current month (up to today)
        days_in_month_so_far = (today - first_day_of_month).days + 1
        
        # Count attendance records for the current month (count distinct days)
        monthly_attendance_days = attendance_records.filter(
            timestamp__date__gte=first_day_of_month,
            timestamp__date__lte=today
        ).values('timestamp__date').distinct().count()
        
        # Calculate the monthly attendance percentage
        if days_in_month_so_far > 0:
            attendance_percentage = round(min(100, (monthly_attendance_days / days_in_month_so_far) * 100))
        else:
            attendance_percentage = 0
            
        # Still calculate days since registration for other stats
        earliest_attendance = attendance_records.last()
        if earliest_attendance:
            earliest_date = earliest_attendance.timestamp.date()
            days_since_registration = (today - earliest_date).days + 1  # +1 to include today
        else:
            days_since_registration = 0"""
    
    # Replace the pattern with the new code using re.DOTALL to match across multiple lines
    new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)
    
    # Write the updated content back to the file
    with open(file_path, 'w') as file:
        file.write(new_content)
    
    print("Attendance rate calculation has been fixed to show monthly rate instead of overall rate.")

if __name__ == "__main__":
    fix_attendance_rate()
