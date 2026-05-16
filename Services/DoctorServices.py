from tkinter import messagebox

from Entities.People import Doctor
from datetime import date, datetime, time, timedelta
from Entities.Languages import lithuanian



def doctor_factory(id, name, last_name, specialization_id):
    return Doctor(id, name, last_name, specialization_id)

def language_factory(id):
    return lithuanian(id)

def get_months():
    return [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

def isMonthAvailable(month, quantity, data):
    # This function checks if a specific month has available slots for a given procedure and quantity.
    # connect to data base to get number of slots for procedure
    DATE_POSITION = 2
    STATUS_POSITION = 3  

    currentDay = data[0][DATE_POSITION].day
    counter = 0
    status = "A"
    size = len(data)
    


    for i in range(0, size):
        date = data[i][DATE_POSITION]
        if date.month == month and data[i][STATUS_POSITION] == status and date.day == currentDay:
            counter += 1
            if counter == quantity:
                return True
        else:
            currentDay = date.day
            counter = 0

    return False

def get_available_months(data,proc_id, quantity):
    # This function retrieves the available months for a doctor based on their schedule.
    # connect to data base to get number of slots for procedure

    if len(data) == 0:
        return []
    firstDate = data[0][2]
    firstmonth = firstDate.month 
    lastMonth = data[len(data)-1][2].month
    currentMonth = firstmonth
    months = [];

    while currentMonth <= lastMonth:
        if isMonthAvailable(currentMonth, quantity, data):
            mylang = language_factory(currentMonth)
            lit_months = mylang.get_months()
            months.append(lit_months)
        currentMonth += 1
    
    return months


def isDayAvailable(day, quantity, data):
    # This function checks if a specific month has available slots for a given procedure and quantity.
    # connect to data base to get number of slots for procedure
    DATE_POSITION = 2
    STATUS_POSITION = 3  

    # messagebox.showinfo("Debug", f"Checking availability for day: {day} with quantity: {quantity} for data: {data}")

    currentDay = data[0][DATE_POSITION].day
    counter = 0
    status = "A"
    size = len(data)
    


    for i in range(0, size):
        date = data[i][DATE_POSITION]
        if date.day == day and data[i][STATUS_POSITION] == status and date.day == currentDay:
            counter += 1
            if counter == quantity:
                return True
        else:
            currentDay = date.day
            counter = 0

    return False

def get_available_Days(data, proc_id, quantity):
    # This function retrieves the available months for a doctor based on their schedule.
    # connect to data base to get number of slots for procedure
    # messagebox.showinfo("Debug", f"Getting available days for procedure ID: {proc_id} with quantity: {quantity} for data: {data}")
    if len(data) == 0:
        return []
    firstDate = data[0][2]
    firstday = firstDate.day 
    lastDay = data[len(data)-1][2].day
    currentDay = firstday
    days = [];

    while currentDay <= lastDay:
        if isDayAvailable(currentDay, quantity, data):
            days.append(currentDay)
        currentDay += 1
    
    return days


def get_available_times(data, proc_id, quantity):
    # This function retrieves the available times for a doctor based on their schedule.
    # connect to data base to get number of slots for procedure

    DATE_POSITION = 2
    STATUS_POSITION = 3 

    counter = 0
    status = "A"
    size = len(data)
    times = [];

    
    for i in range(0, size - quantity + 1):
        date = data[i][DATE_POSITION]
        for j in range(i, i+quantity):
             if data[j][STATUS_POSITION] == status:
                counter += 1
                if counter == quantity:
                    times.append(date)
                    counter = 0
             else:
                counter = 0
                break

    # while currentTime <= lastDay:
        # if isTimeAvailable(currentTime, quantity, data):
            # Times.append(currentTime)
        # currentTime += timedelta(hours=1)
    
    return times
    