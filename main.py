# imports
from check_cpu import check_cpu
from check_ram import check_ram
from check_uptime import check_uptime
from check_disk import check_disk

# main variable defining.
ram = check_ram()
cpu = check_cpu()
uptime = check_uptime()
disk = check_disk("C:/")

# printing output.
print(f"{ram}\n {cpu}\n {uptime}\n {disk}\n")
