import os
os.system('cls' if os.name == 'nt' else 'clear')

print("WELCOME to the VERY amazing Dental office!")
print(" ")
print("Please select a specialization to book an appointment with:")

# script.py
from Services.SpecializationServices import get_specs as get_specializations

# get all items and print them
for spec in get_specializations():
    spec_id, spec_name = spec
    print(f"{spec_id}. {spec_name}")


import msvcrt

valid = {"1", "2", "3", "4", "5"}

while True:
    print("Choose option (1/2/3/4/5): ", end="", flush=True)
    ch = msvcrt.getch().decode("utf-8").lower()
    if ch in valid:
        break

print("\nYou chose:", ch)

