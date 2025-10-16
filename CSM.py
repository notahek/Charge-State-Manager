#!/usr/bin/env python3

import time

path = "/sys/bus/platform/drivers/ideapad_acpi/VPC2004:00/conservation_mode"

try:
    with open(path, "r+") as file:
        contents = file.read()
        print("Previous Bat0 State : ", contents)
        if(int(contents) == 0):
            print("Battery Charging Capped \n")
            file.write("1")
        else:
            print("Battery Charging to 100% \n")
            file.write("0")
        
        file.close()
        
        with open(path, "r") as file2:
            print("New Bat0 State : ", file2.read())
            file2.close()

except Exception as error:
    if type(error) == PermissionError:
        print(f"Please run the script with admin permissions!\t [FAILED] \n")

time.sleep(2)