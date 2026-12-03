# ============================================================
# Resource Centre System
# ============================================================

MENU_MIN = 0
MENU_MAX = 5
MENU_QUIT = 0
MENU_ADD = 1
MENU_DISPLAY = 2
MENU_LOAN = 3
MENU_RETURN = 4
MENU_COUNT_AVAILABLE = 5

TYPE_CAMERA = 1
TYPE_LAPTOP = 2

AVAILABLE = "Yes"
LOANED = "No"


def count_available(items):
    count = 0
    for item in items:
        if item[2] == AVAILABLE:
            count = count + 1
    return count


camera = [
    ["C001", "Nikon COOLPIX L32", AVAILABLE, ""],
    ["C002", "Canon PowerShot A4000 IS", AVAILABLE, ""],
    ["C003", "Olympus TG-6 Tough", AVAILABLE, ""],
]
laptop = [
    ["L001", "Lenovo Yoga Pro 7", AVAILABLE, ""],
    ["L002", "ASUS Vivobook", AVAILABLE, ""],
    ["L003", "HP Pavilion Plus 14", AVAILABLE, ""],
]


def menu():
    menuoption = MENU_MIN - 1
    # Valid choices are 0 to 5 (0 = Quit).
    while not MENU_MIN <= menuoption <= MENU_MAX:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print(f"{MENU_ADD}. Add item")
        print(f"{MENU_DISPLAY}. Display available items")
        print(f"{MENU_LOAN}. Loan item")
        print(f"{MENU_RETURN}. Return item")
        print(f"{MENU_COUNT_AVAILABLE}. Show how many items are available")
        print(f"{MENU_QUIT}. Quit")
        menuoption = int(input("Enter your choice >"))
        if not MENU_MIN <= menuoption <= MENU_MAX:
            print("Invalid choice, please enter again.\n")
    return menuoption


def go():
    menuoption = menu()
    while menuoption != MENU_QUIT:

        if menuoption == MENU_ADD:
            print("")
            print("==============================================")
            print("Add an item")
            print("==============================================")
            print("\nItem types:")
            print(f"{TYPE_CAMERA}. Digital Camera")
            print(f"{TYPE_LAPTOP}. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == TYPE_CAMERA:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                camera.append([tag, desc, AVAILABLE, ""])
                print("Digital camera added.")
            elif item_type == TYPE_LAPTOP:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                laptop.append([tag, desc, AVAILABLE, ""])
                print("Laptop added.")
            else:
                print("Invalid item type.")

        elif menuoption == MENU_DISPLAY:
            print("")
            print("==============================================")
            print("Display available items")
            print("==============================================")
            for i in camera:
                if i[2] == AVAILABLE:
                    print(i[0], i[1])
            for i in laptop:
                if i[2] == AVAILABLE:
                    print(i[0], i[1])

        elif menuoption == MENU_LOAN:
            print("")
            print("==============================================")
            print("Loan an item")
            print("==============================================")
            print("\nItem types:")
            print(f"{TYPE_CAMERA}. Digital Camera")
            print(f"{TYPE_LAPTOP}. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == TYPE_CAMERA:
                for i in camera:
                    if i[2] == AVAILABLE:
                        print(i[0], i[1])
                tag = input("Enter asset tag >")
                due_date = input("Enter due date >")
                for i in camera:
                    if i[0] == tag:
                        if i[2] == AVAILABLE:
                            i[2] = LOANED
                            i[3] = due_date
                            print("Camera", tag, "loaned out.")
            elif item_type == TYPE_LAPTOP:
                for i in laptop:
                    if i[2] == AVAILABLE:
                        print(i[0], i[1])
                tag = input("Enter asset tag >")
                due_date = input("Enter due date >")
                for i in laptop:
                    if i[0] == tag:
                        if i[2] == AVAILABLE:
                            i[2] = LOANED
                            i[3] = due_date
                            print("Laptop", tag, "loaned out.")
            else:
                print("Invalid item type.")

        elif menuoption == MENU_RETURN:
            print("")
            print("==============================================")
            print("Return an item")
            print("==============================================")
            print("\nItem types:")
            print(f"{TYPE_CAMERA}. Digital Camera")
            print(f"{TYPE_LAPTOP}. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == TYPE_CAMERA:
                tag = input("Enter asset tag >")
                for i in camera:
                    if i[0] == tag:
                        i[2] = AVAILABLE
                        i[3] = ""
                        print("Camera", tag, "returned.")
            elif item_type == TYPE_LAPTOP:
                tag = input("Enter asset tag >")
                for i in laptop:
                    if i[0] == tag:
                        i[2] = AVAILABLE
                        i[3] = ""
                        print("Laptop", tag, "returned.")

        elif menuoption == MENU_COUNT_AVAILABLE:
            print("Cameras available:", count_available(camera))
            print("Laptops available:", count_available(laptop))
        else:
            print("Invalid choice.")

        menuoption = menu()

    print("Good bye.")


def tag_unused():
    return "___never___"


go()
