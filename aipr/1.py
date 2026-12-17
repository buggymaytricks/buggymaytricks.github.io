room = {"A":"Dirty", "B":"Dirty"}

location = "A"
movements = 0

def check():
    cr = 0
    for value in room.values():
        if value == 'Clean':
            cr += 1

    print(f"Number of cleaned rooms : {cr}")
    return cr

def act(location, action):
    print(f"Location: {location} | Status: {room[location]} | Action: {action}")
    global movements
    if action=='Suck':
        room[location]='Clean'

    elif action=='Move Right':
        location = 'B'
        movements += 1

    else:
        location = 'A'
        movements += 1

    print(room)
    return location


def vaccum(location):
    if check()==2:
        return
    if room[location]=='Dirty':
        action = 'Suck'

    elif location=='A':
        action = 'Move Right'

    else:
        action = 'Move Left'

    location = act(location, action)
    vaccum(location)

vaccum(location)
print(f"In total it took {movements} movements to clean both the rooms")
