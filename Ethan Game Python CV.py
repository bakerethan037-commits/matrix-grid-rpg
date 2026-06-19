# Combat System ------------------------------------------------------------------------


def enemy_event(enemy_type):
    global enemy_health, enemy_damage, current_weapon, health
    enemy_health = enemy_data[enemy_type]["enemy_health"]
    enemy_damage = enemy_data[enemy_type]["enemy_damage"]
    print (f"A {enemy_type} appears with {enemy_health} health!")


    while health > 0 and enemy_health > 0:
        command2 = input("What would you like to do?")
        if command2 == ("attack"):
            enemy_health -= current_weapon[1]
            print("----------------------------------------------------")
            print(f"You dealt {current_weapon[1]} to the {enemy_type}")
            print(f"Enemy Health: {enemy_health}")
        elif command2 == ("useitem"):
            target_item = input("Which item do you want to use?")
            use_item(target_item)
            continue


        if enemy_health > 0:
            print(f"The {enemy_type} dealt {enemy_damage} damage to you")
            health -= enemy_damage
            print(f"Your Health: {health}")


        if enemy_health <= 0:
            print("Enemy defeated")
            break




# Item functions  ----------------------------------------------------------------------


def mushroom():
    global health
    if health == 100:
        print("You already have full health")
        return False
    elif health + 15 > 100:
        health = 100
        print(f"Used mushroom. You now have {health} health.")
    else:
         health += 15
         print(f"Used mushroom. You now have {health} health.")
         return True


def healingpotion():
    global health
    if health == 100:
        print("You already have full health")
        return False
    elif health + 50 > 100:
        health = 100
        print(f"Used healing potion. You now have {health} health.")
    else:
         health += 50
         print(f"Used healing potion. You now have {health} health.")
         return True


def soup():
    global health
    if health == 100:
        print("You already have full health")
        return False
    elif health + 30 > 100:
        health = 100
        print(f"Used soup. You now have {health} health.")
    else:
         health += 30
         print(f"Used soup. You now have {health} health.")
         return True


# Item use  ----------------------------------------------------------------------------


def use_item(item_name):
    if item_name in inventory:
        action_func = item_effects.get(item_name)
        if action_func is not None:
            if action_func():
                inventory.remove(item_name)
        else:
            print(f"The {item_name} cannot be used right now.")
    else:
        print("You don't have that item.")


def additem(item):
    yg = 1
    if len(inventory) < 5:
        inventory.append(item)
    else:
        print("Inventory is full")
        swap = input("Would you like to swap it for another item? y/n: ")
        if swap == "y":
            while yg == 1:
                which = input("What item would you like to swap it with? ")
                if which in inventory:
                    inventory.remove(which)
                    inventory.append(item)
                    print(f"Swapped {which} for {item}.")
                    yg = 0
                else:
                    print("Not in your inventory")
        else:
            print("Item discarded")


def swap_weapon(new_weapon_name):
    global current_weapon


    new_damage = weapon_data[new_weapon_name]["damage"]


    print(f"--- WEAPON OVERVIEW ---")
    print(f"Current Weapon: {current_weapon[0]} (Damage: {current_weapon[1]})")
    print(f"Found Weapon: {new_weapon_name} (Damage: {new_damage})")


    choice = input(f"Would you like to swap your {current_weapon[0]} for the {new_weapon_name}? y/n: ")
    if choice == "y":
        current_weapon = [new_weapon_name, new_damage]
        print(f"You successfully equipped the {new_weapon_name}!")
    else:
        print(f"You left the {new_weapon_name} behind.")




#Movement System  ----------------------------------------------------------------------


def north():
    global column, room
    if column > 0:
        column = column - 1
        room = minimap[column][row]
        checkitem(room)
        print (room)
    else:
        print ("You have reached the north barrier")


def south():
    global column, room
    if column < 7:
        column = column + 1
        room = minimap[column][row]
        checkitem(room)
        print (room)
    else:
        print ("You have reached the south barrier")


def east():
    global row, room
    if row < 7:
        row = row + 1
        room = minimap[column][row]
        checkitem(room)
        print (room)
    else:
        print ("You have reached the east barrier")


def west():
    global row, room
    if row > 0:
        row = row - 1
        room = minimap[column][row]
        checkitem(room)
        print (room)
    else:
        print ("You have reached the west barrier")


# Database  ----------------------------------------------------------------------------


enemy_data = {
    "goblin":{"enemy_health": 30, "enemy_damage": 5},
    "ghost":{"enemy_health": 20, "enemy_damage": 10}
}
weapon_data = {
    "fists":{"damage": 5},
    "wood_sword":{"damage": 10},
    "wrench":{"damage": 15}
}


item_effects = {
    "mushroom": mushroom,
    "soup": soup,
    "healingpotion": healingpotion
}


# Item location on minimap  ------------------------------------------------------------


def checkitem(coord):
    items = [
        [(4,3), "mushroom"],
        [(7,2), "soup"],
        [(0,0), "healingpotion"],
        [(2,3), "wood_sword"],
        [(5,5), "wrench"],
    ]
    for item_coord, item_name in items:
        if coord == item_coord:
            print(f"\n You found a {item_name}!")


            if item_name in weapon_data:
                    swap_weapon(item_name)
            else:
                additem(item_name)




minimap = [
    [(0,7), (1,7), (2,7), (3,7), (4,7), (5,7), (6,7), (7,7)],
    [(0,6), (1,6), (2,6), (3,6), (4,6), (5,6), (6,6), (7,6)],
    [(0,5), (1,5), (2,5), (3,5), (4,5), (5,5), (6,5), (7,5)],
    [(0,4), (1,4), (2,4), (3,4), (4,4), (5,4), (6,4), (7,4)],
    [(0,3), (1,3), (2,3), (3,3), (4,3), (5,3), (6,3), (7,3)],
    [(0,2), (1,2), (2,2), (3,2), (4,2), (5,2), (6,2), (7,2)],
    [(0,1), (1,1), (2,1), (3,1), (4,1), (5,1), (6,1), (7,1)],
    [(0,0), (1,0), (2,0), (3,0), (4,0), (5,0), (6,0), (7,0)]
    ]


# Variables  ---------------------------------------------------------------------------


current_weapon = ["Fists", 5]
enemy_health = 0
inventory = []
stepstaken = 0
health = 100
row = 0
column = 0
playing = 1
room = minimap[column][row]


# Commands  ----------------------------------------------------------------------------


while playing == 1:
    if health <= 0:
        print ("You ran out of life")
        playing = 0
        break




    command = input("Input a command")
    if command == ("north"):
        north()
        stepstaken += 1
    elif command == ("south"):
        south()
        stepstaken += 1
    elif command == ("east"):
        east()
        stepstaken += 1
    elif command == ("west"):
        west()
        stepstaken += 1
    elif command == ("quit"):
        playing = 0
        print(f"Steps Taken: {stepstaken}")
        print(f"Health: {health}")
    elif command == ("add"):
        a = input("Input item")
        additem(a)
        print(inventory)
    elif command == ("viewinv"):
        print("\n=== INVENTORY ===")
        print(f"Equipped Weapon: {current_weapon[0]} (Damage: {current_weapon[1]})")
        print(f"Backpack Slots ({len(inventory)}/5): {inventory}")
        print("=================")
    elif command == ("useitem"):
        print(f"Your inventory: {inventory}")
        target_item = input("Which item do you want to use? ")
        use_item(target_item)
    elif command == ("rh"):
        health -= 10
        print (health)
    elif command == ("etest"):
        enemy_event("ghost")
    elif command == ("help"):
        print("=== COMMAND LIST ===")
        print("Move North: north")
        print("Move South: south")
        print("Move West: west")
        print("Move East: east")
        print("View Inventory: viewinv")
        print("Use Item From Inventory: useitem")
        print("Exit Game: quit")
        print("")
        print("=== COMBAT COMMAND LIST ===")
        print("Attack: attack")
        print("Use Item From Inventory: useitem")
        print("")
print("end")








