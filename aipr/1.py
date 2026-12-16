
room = {"A": "Dirty", "B": "Dirty"}
location = "A"
movements = 0

def act(location, action):
    global movements

    print(location, action)

    if action == "Suck":
        room[location] = "Clean"
    elif action == "Move Right":
        location = "B"
        movements += 1
    else:
        location = "A"
        movements += 1

    return location

def vacuum(location):
    if all(v == "Clean" for v in room.values()):
        return

    if room[location] == "Dirty":
        action = "Suck"
    elif location == "A":
        action = "Move Right"
    else:
        action = "Move Left"

    location = act(location, action)
    vacuum(location)

vacuum(location)

print("Rooms cleaned:", list(room.values()).count("Clean"))
print("Movements:", movements)
