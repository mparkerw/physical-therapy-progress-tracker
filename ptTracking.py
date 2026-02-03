#This is a code for my PT Progression
import csv
from datetime import date
from dateutil import parser

FILENAME = "pt_log.csv"

#Prompt for date or default it with today
today = date.today().isoformat()
user_date = input(f"Enter date (default = {today}) ")

if not user_date:
    final_date = today
else:
    try:
        parsed = parser.parse(user_date)
        final_date = parsed.date().isoformat()
    except ValueError:
        print("Could not understand that date, , using today instead.")
        final_date = today
print("Date being used:",final_date)

#distance walk summation in list
print("Distance Walked, type 'done' when finished: ")
distances = []
while True:
    tim_walk = input("> ")
    if tim_walk.lower() == "done":
        break
    try:
        mins = float(tim_walk)
        distances.append(mins)
    except ValueError:
        print("Enter a number or 'done' ")
total_distance = sum(distances)
print("Distance Walked:",total_distance)

#Calc time_walk using the total time if prompted
time_walk = int(input("Time Walked (enter 0 to default calculation) "))
if time_walk == 0: 
    time_walk = total_distance / 0.05
print("Time Walked:",time_walk)

feel = input("Foot Pain (1-10), enter 'help' for scale ")
if feel == 'help':
    print("9 - 10: Swollen and very painful to walk\n"
          "7 - 8: Throbbing a lot all day and painful to walk after a bit\n"
          "5 - 6: Hurts as much as when I first started PT\n"
          "3 - 4: A little pain when walking or feels very tight when stretched\n"
          "1 - 2: Very little pain throughout the day and feels loose when stretched\n"
          )
    feel = input("Foot Pain (1-10) ")

n_feel = int(feel)
if n_feel < 1 or n_feel > 10:
    print("Enter a Number 1-10")
    n_feel = int(input("Foot Pain (1-10) "))

shoes = input("Shoes Worn: ").capitalize()
if shoes not in ['Hokas','Non-running sneakers','Non-sneakers']:
    print("Input either: Hokas or Non-Running Sneakers or Non-Sneakers")
    shoes = input("Shoes Worn: ").capitalize()

dan_pad = input("Dancer Pad Worn? (Y/N) ").upper()
if dan_pad not in ['Y','N']:
    print("Input Y or N")
    dan_pad = input("Dancer Pad Worn? (Y/N) ").upper()

row = [final_date,total_distance,time_walk,feel,shoes,dan_pad]
with open(FILENAME, mode="a", newline="") as file:
    writer = csv.writer(file)
    
    #check to see if the file is empty
    if file.tell() == 0:
        writer.writerow(["Date", "Distance", "Duration", "Feeling", "Shoes", "DancerPad"])
    writer.writerow(row)
print("Data saved to", FILENAME)