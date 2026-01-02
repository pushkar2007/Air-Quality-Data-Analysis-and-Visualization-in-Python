from scatterplot import scatterplot
from world import world
from groupedbarplot import grouped
from maxmin import maxmin
from linelot import linelot
print(
    "Which graph you want to see\n1)Graph of AQI of different contries in 2024\n2)Graph of day-by-day AQI(2018-2024)for Indian Cities\n" \
    "3)Graph of yearly average AQI of Indian Cities \n4)Max and Min AQI over 5 years for Indian Cities\n5)Graph of comparision of AQI of every cities per year"
)
while True:
    a=int(input("Enter the nummber for the graph to want to see:"))

    if a==1:
        world()
    elif a==2:
        scatterplot()
    elif a==3:
        grouped()
    elif a==4:
        maxmin()
    elif a==5:
        linelot()
    else:
        print("Please enter valid number")
    ch = input("Pls give y/N:")
    if ch.lower()=='n':
        break


