"""
Create a python program that asks the user how far they want to travel. If they want to travel less than three miles tell them to ride Bicycle.
If they want to travel more than three miles, but less than three hundred miles, tell them to ride motor-cycle. if they want to travel three 
hundred miles or more tell them to drive a super car .

sample output:
how far would you like to travel in miles ? 2500
i suggest super car to your destination
 """

def travel(distance):
    if distance<3:
        print(f"I suggest Bicycle to your destination")
    elif distance>3 and distance<300:
        print(f"I suggest motor-cycle to your destination")
    else:
        print(f"I suggest Super car to your destination")
distance=int(input("how far would you like to travel in mile ?"))
travel(distance)
