# this are used in case of mutual exclusivity out of n conditions at a time only one can happe 

color = "red"

if color == "red": 
    print("stop")
elif color == "yellow": 
    print("wait")
elif color == "green": 
    print("go")
else: 
    print("Invalid color")