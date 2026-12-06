# pc-doctor 2026 dec

## as of beta release v0.1.0. a PC health check that runs through a series of checks and returns a Dict. 

This is a PC health scan. It will return a Dict printed in the terminal of your current PC at this point it does 
* CPU: average usage across all logical processors, plus the busiest single core (an average can hide a core stuck at 100%) 
* RAM: checks the total amount of Ram as well as the used and its percentage.
* DISK: checks the total, free, used and its percentage of usage of your selected drive 
* UPTIME: checks the length of your current session

### HOW IT WORKS ###
Each check is under is own module (check_cpu.py, check_ram.py,...) and returns a dictionary. Every dictionary starts with the same two keys:
{Name: ..., status: ...,)

after those each check adds the fields it needs. Because every result has the same shape means in the future plans main can loop over all checks and report them the same way. Adding a new check means writing one new module, without changing the others.
statuses are decided by check_status.py so all thresholds live in one place 

value out of 100
* 50 or lower status ok
* 51 to 80 status warning
* above 80 status critical

## REQUIREMENTS ##
python 3.9 or newer
psutil

# INSTALL # 
git clone https://github.com/Zanehex/pc-doctor.git
cd pc-doctor
pip install psutil

# USAGE #

python main.py

# example output #
{'Name': 'check_ram', 'Status': 'ok', 'total': '31 GB, 158 MB', 'used': '14 GB, 805 MB', 'percent': 47.5}
 {'Name': 'check_cpu', 'Status': 'ok', 'average': 10.54, 'busiest_core': 'ok at 34.4', 'total_lp': 16}
 {'Name': 'check_uptime', 'Status': '', 'time_up': {'weeks': 0.0, 'days': 0.0, 'hours': 4.0}}
 {'Name': 'check_disk', 'Status': 'ok', 'total': '1861 GB, 959 MB', 'free': '999 GB, 943 MB', 'used': '862 GB, 16 MB', 'percent': 46.3}

# KNOWN ISSUES # 

main has check_disk path hardcoded to be the C drive 
check_cpu: showing per-core usage is controlled by a hardcoded flag (show_lp) instead of an option 


 
