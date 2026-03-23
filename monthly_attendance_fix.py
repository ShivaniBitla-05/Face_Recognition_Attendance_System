# Replace the attendance percentage calculation in your student_dashboard view function
# with this code to calculate monthly attendance instead of overall attendance

# Find this section in your views.py file:
"""
# Calculate attendance percentage (assuming one attendance per day)
# Get the earliest attendance date
earliest_attendance = attendance_records.last()
if earliest_attendance:
    earliest_date = earliest_attendance.timestamp.date()
    days_since_registration = (today - earliest_date).days + 1  # +1 to include today
    if days_since_registration > 0:
        attendance_percentage = min(100, (attendance_count / days_since_registration) * 100)
    else:
        attendance_percentage = 0
else:
    days_since_registration = 0
    attendance_percentage = 0
"""

# Replace it with this code:
"""
# Calculate MONTHLY attendance percentage instead of overall
current_month = today.month
current_year = today.year

# Get the first day of the current month
first_day_of_month = timezone.datetime(current_year, current_month, 1).date()

# Get the number of days in the current month (up to today)
days_in_month_so_far = (today - first_day_of_month).days + 1

# Count attendance records for the current month (count distinct days)
monthly_attendance_count = attendance_records.filter(
    timestamp__date__gte=first_day_of_month,
    timestamp__date__lte=today
).values('timestamp__date').distinct().count()

# Calculate the monthly attendance percentage
if days_in_month_so_far > 0:
    attendance_percentage = round(min(100, (monthly_attendance_count / days_in_month_so_far) * 100))
else:
    attendance_percentage = 0
    
# Still calculate days since registration for other stats
earliest_attendance = attendance_records.last()
if earliest_attendance:
    earliest_date = earliest_attendance.timestamp.date()
    days_since_registration = (today - earliest_date).days + 1  # +1 to include today
else:
    days_since_registration = 0
"""
