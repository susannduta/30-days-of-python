"""
Day 16: Python datetime
30 Days of Python Course
"""

from datetime import datetime, date, time, timedelta
# LESSON EXAMPLES & DEMONSTRATIONS

# 1. Getting datetime information
now = datetime.now()
day = now.day
month = now.month
year = now.year
hour = now.hour
minute = now.minute
second = now.second
timestamp = now.timestamp()

# 2. Formatting Date Output Using strftime
new_year = datetime(2020, 1, 1)
formatted_time_one = now.strftime("%m/%d/%Y, %H:%M:%S")
formatted_time_two = now.strftime("%d/%m/%Y, %H:%M:%S")

# 3. String to Time Using strptime
date_string_example = "5 December, 2019"
date_object_example = datetime.strptime(date_string_example, "%d %B, %Y")

# 4. Using date objects
d = date(2020, 1, 1)
today_date = date.today()

# 5. Time objects
time_a = time()
time_b = time(10, 30, 50)
time_c = time(hour=10, minute=30, second=50)
time_d = time(10, 30, 50, 200555)

# 6. Differences using timedelta
t1 = timedelta(weeks=12, days=10, hours=4, seconds=20)
t2 = timedelta(days=7, hours=5, minutes=3, seconds=30)
t3 = t1 - t2

# EXERCISES: DAY 16

# 1. Get current day, month, year, hour, minute, and timestamp
current_now = datetime.now()
current_day = current_now.day
current_month = current_now.month
current_year = current_now.year
current_hour = current_now.hour
current_minute = current_now.minute
current_timestamp = current_now.timestamp()


# 2. Format current date: "%m/%d/%Y, %H:%M:%S"
formatted_current_date = current_now.strftime("%m/%d/%Y, %H:%M:%S")


# 3. Change time string "5 December, 2019" to a datetime object
target_date_string = "5 December, 2019"
parsed_date = datetime.strptime(target_date_string, "%d %B, %Y")


# 4. Calculate time difference between now and next New Year
next_year = current_year + 1
upcoming_new_year = datetime(next_year, 1, 1)
time_until_new_year = upcoming_new_year - current_now


# 5. Calculate time difference between 1 January 1970 and now
epoch_start = datetime(1970, 1, 1)
time_since_epoch = current_now - epoch_start


# 6. Practical uses of the datetime module (Function returning explanation & use cases)
def explain_datetime_use_cases():
    """Returns practical real-world applications of the datetime module."""
    use_cases = [
        "Time Series Analysis: Processing temporal data in pandas, stock trends, and sensor logs.",
        "Application Logging: Timestamping database events, user sign-ins, and error logs.",
        "Content Scheduling: Managing scheduled blog posts, cron jobs, and notification queues.",
        "Authentication & Security: Setting expiry times on JWT tokens, passwords, or session cookies.",
        "Age & Duration Calculation: Calculating user ages, subscription trial periods, or SLA deadlines."
    ]
    return use_cases
