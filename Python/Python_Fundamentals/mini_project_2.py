"""
Let us assume you are planning to use your python skills to build a PBLapp for mobile you decide to host your application on servers running in the
cloud you pick a hosting provider that charges $0.51 per hour you will launch your service using one server and want to know how much it will cost 
to operate per day per week per month 

Write a python program that displays the answers to the following questions
how much does it cost to operate one server per day?
how much does it cost to operate one server per week?
how much does it cost to operate one server per month?
how many days can i operate one server with $918?
"""
def PBLapp(query):
    cost = 0.51  # Cost for one hour hosting on one server
    cost_per_day = cost * 24
    
    if query == 1:
        print(f"The cost to operate one server per day is: ${cost_per_day:.2f}")
    elif query == 2:
        print(f"The cost to operate one server per week is: ${cost_per_day * 7:.2f}")
    elif query == 3:
        print(f"The cost to operate one server per month is: ${cost_per_day * 30:.2f}")
    elif query == 4:
        days = 918 / cost_per_day
        print(f"You can operate one server for {days:.1f} days with $918")
    else:
        print("Invalid query. Please enter a number between 1 and 4.")

# Run the function for all questions to display answers
for i in range(1, 5):
    PBLapp(i)
