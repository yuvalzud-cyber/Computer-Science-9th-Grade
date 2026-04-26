students_db = {
    "1000000001": {"first_name": "John",      "last_name": "Smith",     "grade": 7, "score": 85},
    "1000000002": {"first_name": "Emily",     "last_name": "Brown",     "grade": 8, "score": 72},
    "1000000003": {"first_name": "Daniel",    "last_name": "Johnson",   "grade": 9, "score": 91},
    "1000000004": {"first_name": "Sarah",     "last_name": "Williams",  "grade": 7, "score": 64},
    "1000000005": {"first_name": "Michael",   "last_name": "Jones",     "grade": 8, "score": 78},
    "1000000006": {"first_name": "Olivia",    "last_name": "Miller",    "grade": 9, "score": 88},
    "1000000007": {"first_name": "David",     "last_name": "Davis",     "grade": 7, "score": 53},
    "1000000008": {"first_name": "Emma",      "last_name": "Garcia",    "grade": 8, "score": 69},
    "1000000009": {"first_name": "James",     "last_name": "Martinez",  "grade": 9, "score": 95},
    "1000000010": {"first_name": "Sophia",    "last_name": "Rodriguez", "grade": 7, "score": 41},
    "1000000011": {"first_name": "William",   "last_name": "Wilson",    "grade": 8, "score": 74},
    "1000000012": {"first_name": "Ava",       "last_name": "Anderson",  "grade": 9, "score": 82},
    "1000000013": {"first_name": "Benjamin",  "last_name": "Taylor",    "grade": 7, "score": 60},
    "1000000014": {"first_name": "Mia",       "last_name": "Thomas",    "grade": 8, "score": 77},
    "1000000015": {"first_name": "Lucas",     "last_name": "Moore",     "grade": 9, "score": 99},
    "1000000016": {"first_name": "Charlotte", "last_name": "Jackson",   "grade": 7, "score": 48},
    "1000000017": {"first_name": "Henry",     "last_name": "White",     "grade": 8, "score": 66},
    "1000000018": {"first_name": "Amelia",    "last_name": "Harris",    "grade": 9, "score": 90},
    "1000000019": {"first_name": "Alexander", "last_name": "Clark",     "grade": 7, "score": 55},
    "1000000020": {"first_name": "Ella",      "last_name": "Lewis",     "grade": 8, "score": 71},
}


# checks that input is a number between min and max
def checkinput(min, max, whattoprint):
    input0 = ""
    numbers = [str(x) for x in range(min, max + 1)]
    while input0 not in numbers:
        input0 = input(whattoprint)
    return int(input0)


def namesvalildcheck(whattowrite):
    validname = False
    while validname == False:
        name = input(whattowrite)
        name = name.lower()
        validname = True
        for i in name:
            if not i.isalpha():
                validname = False
                break
    return name


def numstuineveryage():
    input1 = checkinput(7, 9, "choose a age group(num between 7 to 9)")
    numstu = 0

    for key, student in students_db.items():
        if student["grade"] == input1:
            numstu += 1

    print(numstu)


def aveineveryage():
    input2 = checkinput(7, 9, "choose a age group(num between 7 to 9)")
    total = 0
    count = 0

    for key, student in students_db.items():
        if student["grade"] == input2:
            total += student["score"]
            count += 1

    # divide total by how many students we counted
    print("the average in this age group is:", total / count)


def changegrade():
    found = False
    firstname = namesvalildcheck("enter first name: ")
    lastname = namesvalildcheck("enter last name: ")

    for key, student in students_db.items():
        if firstname == student["first_name"].lower() and lastname == student["last_name"].lower():
            newgrade = checkinput(0, 100, "choose a new grade (num between 0 to 100)")
            print("the old grade is:", student["score"])
            oldgrade = student["score"]

            if oldgrade >= newgrade:
                print("the grade isnt change")
            elif oldgrade < newgrade:
                students_db[key]["score"] = newgrade
                print("the new grade is:", newgrade)
                print(students_db[key])

            found = True
            break

    if found == False:
        print("there isnt student in that name")


def addstudent():
    newstudent = {}
    newstudent["first_name"] = namesvalildcheck("enter first name: ")
    newstudent["last_name"] = namesvalildcheck("enter last name: ")
    newstudent["grade"] = checkinput(7, 9, "choose a age group(num between 7 to 9)")
    newstudent["score"] = checkinput(0, 100, "choose a grade (num between 0 to 100)")

    keys = list(students_db.keys())
    # take the last id and add 1 to make a new unique id
    new_id = str(int(keys[len(keys) - 1]) + 1)

    print("new student info:", newstudent)
    students_db[new_id] = newstudent


def removestudentorchangeagegroup():
    inputuser = checkinput(1, 2, "choose a 1 or 2 (1 for remove student and 2 for change a age group of a student )")
    firstname = namesvalildcheck("enter first name: ")
    lastname = namesvalildcheck("enter last name: ")
    found = False

    for key, student in students_db.items():
        if firstname == student["first_name"].lower() and lastname == student["last_name"].lower():
            found = True

            if inputuser == 1:
                del students_db[key]
                break

            elif inputuser == 2:
                inputnum = checkinput(7, 9, "choose a age group(num between 7 to 9)")
                if inputnum == student["grade"]:
                    print("the age group hasnt changed")
                else:
                    students_db[key]["grade"] = inputnum
                    print("the new age group is:", inputnum)
                    print("the student info is:", students_db[key])

            break

    if found == False:
        print("there isnt student in that name")


def outstanding_student():
    inputnum = checkinput(7, 10, "Enter 7-9 for an age group or 10 for the outstanding student in the whole school: ")

    if 7 <= inputnum <= 9:
        groupage = []

        for key, student in students_db.items():
            if student["grade"] == inputnum:
                groupage.append(student)

        topstudent = []
        topgrade = 0

        for i in range(len(groupage)):
            if groupage[i]["score"] > topgrade:
                topgrade = groupage[i]["score"]
                topstudent.clear()
                topstudent.append(groupage[i])
            elif groupage[i]["score"] == topgrade:
                topstudent.append(groupage[i])

        if len(topstudent) == 1:
            print("The top student in that age group is:",
                  topstudent[0]["first_name"] + " " + topstudent[0]["last_name"])
        else:
            print("The top students in that age group are:")
            for i in range(len(topstudent)):
                print(topstudent[i]["first_name"] + " " + topstudent[i]["last_name"])

    elif inputnum == 10:
        topstudent = []
        topgrade = 0

        for key, student in students_db.items():
            if student["score"] > topgrade:
                topgrade = student["score"]
                topstudent.clear()
                topstudent.append(student)
            elif student["score"] == topgrade:
                topstudent.append(student)

        if len(topstudent) == 1:
            print("The top student in school is:",
                  topstudent[0]["first_name"] + " " + topstudent[0]["last_name"])
        else:
            print("The top students in school are:")
            for i in range(len(topstudent)):
                print(topstudent[i]["first_name"] + " " + topstudent[i]["last_name"])


find = False
while not find:

    input0 = checkinput(1,7,"enter a num between 1-7\n1.find how mach students is in a age group\n2. find the average in every age group\n3.change a grade for a student\n4.add a student \n5.remove student or change age group for a student\n6.find a outstanding student\n7.exit ")
    if input0 == 1:
        numstuineveryage()

    elif input0 == 2:
        aveineveryage()

    elif input0 == 3:
        changegrade()

    elif input0 == 4:
        addstudent()

    elif input0 == 5:
        removestudentorchangeagegroup()

    elif input0 == 6:
        outstanding_student()

    elif input0 == 7:
        find = True
