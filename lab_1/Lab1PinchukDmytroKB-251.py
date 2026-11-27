
# updated list with additional fields
students = [
    {"name":"Bob",  "surname":"Smith",   "phone":"0631234567", "course":"1"},
    {"name":"Emma", "surname":"Brown",   "phone":"0631234567", "course":"2"},
    {"name":"Jon",  "surname":"Doe",     "phone":"0631234567", "course":"3"},
    {"name":"Zak",  "surname":"Johnson", "phone":"0631234567", "course":"4"}
]


# sorting function using lambda for comfortable sorting by name 
def sortList():
    students.sort(key=lambda student: student["name"].lower())

# updated print function to include all fields
def printAllList():
    for elem in students:
        strForPrint = (
            "Student name is " + elem["name"] +
            ", Surname is " + elem["surname"] +
            ", Phone is " + elem["phone"] +
            ", Course is " + elem["course"]
        )
        print(strForPrint)

# function to add a new student fields and sort the list after addition
def addNewElement():
    name = input("Please enter student name: ")
    surname = input("Please enter student surname: ")
    phone = input("Please enter student phone: ")
    course = input("Please enter student course: ")
    newItem = {
        "name": name,
        "surname": surname,
        "phone": phone,
        "course": course
    }
    students.append(newItem)
    sortList()
    print("New element has been added")
    return    

# function to delete a student fields by name
def deleteElement():
    name = input("Please enter the name to be deleted: ")
    deletePosition = -1
    for item in students:
        if name == item["name"]:
            deletePosition = students.index(item)
            break
    if deletePosition == -1:
        print("Element was not found")
    else:
        print("Delete position " + str(deletePosition))
        del students[deletePosition]


# function to update a student field by name, with sorting the list after update
def updateElement():
    name = input("Please enter name to be updated: ")
    updatePosition = -1
    for item in students:
        if name == item["name"]:
            updatePosition = students.index(item)
            break
    if updatePosition == -1:
        print("Element was not found")
        return

    new_name = input("Please enter new student name: ")
    new_surname = input("Please enter new student surname: ")
    new_phone = input("Please enter new student phone: ")
    new_course = input("Please enter new student course: ")

    updatedItem = {
        "name": new_name,
        "surname": new_surname,
        "phone": new_phone,
        "course": new_course
    }

    students[updatePosition] = updatedItem
    sortList()
    print("Element has been updated")
    return


def main():
    while True:
        chouse = input("Please specify the action [ C create, U update, D delete, P print,  X exit ] ")
        match chouse:
            case "C" | "c":
                print("New element will be created:")
                addNewElement()
                printAllList()
            case "U" | "u":
                print("Existing element will be updated")
                updateElement()
                printAllList()
            case "D" | "d":
                print("Element will be deleted")
                deleteElement()
            case "P" | "p":
                print("List will be printed")
                printAllList()
            case "X" | "x":
                print("Exit")
                break
            case _:
                print("Wrong chouse")

main()