# Imports
import time 
import psutil
from check_status import check_status
# function; grabs the raw uptime in seconds, converts the seconds into weeks, days, hours, returning this as a dict 
def check_uptime():
    # Raw second's answer 
    uptime = time.time() - psutil.boot_time()
    # readablility
    minutes, seconds = divmod(uptime, 60)
    hours, minutes = divmod(minutes, 60)
    days, hours = divmod(hours, 24)
    weeks, days = divmod(days, 7)
    status = check_status(days, 7, 14, 30)
    time_up = {"weeks": weeks, "days": days, "hours": hours}
    uptime = {"Name": "check_uptime",  "Status": status, "time_up": time_up}
    return uptime


