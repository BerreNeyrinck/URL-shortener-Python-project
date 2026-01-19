

def display_Inputs(arg1=12, *args, **kwargs):
    print("Je gebruikte volgende positionele argumenten:")

    print("grebruikte pos- args")
    for x in range(0, len(args)):
        print(args[x])
    
    print("gebruikte keyword args:")
    print(arg1)

dictItem = {1: 100, 2: 200, 3:300}
display_Inputs(1,"A","b","c",'c', dictItem)