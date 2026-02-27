biglist = [
    ["John", "Smith", 7, 85],
    ["Emily", "Brown", 8, 72],
    ["Daniel", "Johnson", 9, 91],
    ["Sarah", "Williams", 7, 64],
    ["Michael", "Jones", 8, 78],
    ["Olivia", "Miller", 9, 88],
    ["David", "Davis", 7, 53],
    ["Emma", "Garcia", 8, 69],
    ["James", "Martinez", 9, 95],
    ["Sophia", "Rodriguez", 7, 41],
    ["William", "Wilson", 8, 74],
    ["Ava", "Anderson", 9, 82],
    ["Benjamin", "Taylor", 7, 60],
    ["Mia", "Thomas", 8, 77],
    ["Lucas", "Moore", 9, 99],
    ["Charlotte", "Jackson", 7, 48],
    ["Henry", "White", 8, 66],
    ["Amelia", "Harris", 9, 90],
    ["Alexander", "Clark", 7, 55],
    ["Ella", "Lewis", 8, 71]
]

def checkinput(min, max, whattoprint):
    input0 = ""
    numbers = [str(x) for x in range(min, max + 1)]
    while input0 not in numbers:
        input0 = input(whattoprint)
    return int(input0)


def numstuineveryage():
    input1 = checkinput(7, 9, "choose a age group(num between 7 to 9)")
    numstu = 0

    for i in range(len(biglist)):
        if biglist[i][2] == input1:
            numstu += 1

    print(numstu)


def aveineveryage():
    input2 = checkinput(7, 9, "choose a age group(num between 7 to 9)")
    total = 0
    count = 0

    for i in range(len(biglist)):
        if biglist[i][2] == input2:
            total += biglist[i][3]
            count += 1

    print("the average in this age group is:", total / count)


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


def changegrade():
    found = False
    firstname = namesvalildcheck("enter first name: ")
    lastname = namesvalildcheck("enter last name: ")

    for i in range(len(biglist)):
        if firstname == biglist[i][0].lower() and lastname == biglist[i][1].lower():
            newgrade = checkinput(0, 100, "choose a new grade (num between 0 to 100)")
            print("the old grade is:", biglist[i][3])
            oldgrade = biglist[i][3]

            if oldgrade >= newgrade:
                print("the grade isnt change")
            elif oldgrade < newgrade:
                biglist[i][3] = newgrade
                print("the new grade is:", newgrade)
                print(biglist[i])

            found = True
            break

    if found == False:
        print("there isnt student in that name")


def addstudent():
    newstudent = []
    newstudent.append(namesvalildcheck("enter first name: "))
    newstudent.append(namesvalildcheck("enter last name: "))
    newstudent.append(checkinput(7, 9, "choose a age group(num between 7 to 9)"))
    newstudent.append(checkinput(0, 100, "choose a grade (num between 0 to 100)"))

    print("new student info:", newstudent)
    biglist.append(newstudent)


def removestudentorchangeagegroup():
    inputuser = checkinput(1, 2, "choose a 1 or 2 (1 for remove student and 2 for change a age group of a student )")
    firstname = namesvalildcheck("enter first name: ")
    lastname = namesvalildcheck("enter last name: ")
    found = False

    for i in range(len(biglist)):
        if firstname == biglist[i][0].lower() and lastname == biglist[i][1].lower():
            found = True

            if inputuser == 1:
                biglist.remove(biglist[i])
                break

            elif inputuser == 2:
                inputnum = checkinput(7, 9, "choose a age group(num between 7 to 9)")
                if inputnum == biglist[i][2]:
                    print("the age group hasnt changed")
                else:
                    biglist[i][2] = inputnum
                    print("the new age group is:", inputnum)
                    print("the student info is:", biglist[i])

            break

    if found == False:
        print("there isnt student in that name")


def outstanding_student():
    inputnum = checkinput(7, 10, "Enter 7-9 for an age group or 10 for the outstanding student in the whole school: ")

    if 7 <= inputnum <= 9:
        groupage = []

        for i in range(len(biglist)):
            if biglist[i][2] == inputnum:
                groupage.append(biglist[i])

        topstudent = []
        topgrade = 0

        for i in range(len(groupage)):
            if groupage[i][3] > topgrade:
                topgrade = groupage[i][3]
                topstudent.clear()
                topstudent.append(groupage[i])
            elif groupage[i][3] == topgrade:
                topstudent.append(groupage[i])

        if len(topstudent) == 1:
            print("The top student in that age group is:",
                  topstudent[0][0] + " " + topstudent[0][1])
        else:
            print("The top students in that age group are:")
            for i in range(len(topstudent)):
                print(topstudent[i][0] + " " + topstudent[i][1])

    elif inputnum == 10:
        topstudent = []
        topgrade = 0

        for i in range(len(biglist)):
            if biglist[i][3] > topgrade:
                topgrade = biglist[i][3]
                topstudent.clear()
                topstudent.append(biglist[i])
            elif biglist[i][3] == topgrade:
                topstudent.append(biglist[i])

        if len(topstudent) == 1:
            print("The top student in school is:",
                  topstudent[0][0] + " " + topstudent[0][1])
        else:
            print("The top students in school are:")
            for i in range(len(topstudent)):
                print(topstudent[i][0] + " " + topstudent[i][1])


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
