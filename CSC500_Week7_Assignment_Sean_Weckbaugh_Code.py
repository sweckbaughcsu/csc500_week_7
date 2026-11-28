#main program routine
def main():

    #get the courses
    course_info = get_course_info()

    try:
        #create the dictionaries
        rooms_dict, instructors_dict, times_dict = get_rooms_instructors_and_times(course_info)
    except Exception as exc:
        print(exc)
        return
    
    #prompt the user for a course number
    print("Please enter a course number.")
    #convert to uppercase, so csc101 and CSC101 mean the same thing
    response = input().strip().upper()

    #if a key is found, print the room number, instructor and meeting time
    if response in rooms_dict:
        print("Room Number:", rooms_dict[response])
        #the instructors dictionary has the same keys as the rooms dictionary
        print("Instructor:", instructors_dict[response])
        #the times dictionary has the same keys as the rooms dictionary
        print("Meeting Time:", times_dict[response])
    else:
        #print a friendly error message if the course number is not found
        print("Sorry, course number", response, " is not found. Please try again.")

#unit test routine
def unit_tests():

    course_info = get_course_info()

    #make sure there are only five courses
    print(len(course_info) == 5)

    #validate the five entries are what we expect
    print(course_info[0] == ["CSC101", 3004, "Haynes", "TBD"])
    print(course_info[1] == ["CSC102", 4501, "Alvarado", "TBD"])
    print(course_info[2] == ["CSC103", 6755, "Rich", "TBD"])
    print(course_info[3] == ["NET110", 1244, "Burke", "TBD"])
    print(course_info[4] == ["COM241", 1411, "Lee", "TBD"])

    error_message = ""

    #create a duplicate item
    course_info[1] = ["CSC101", 3004, "Haynes", "TBD"]

    rooms_dict = {} 
    instructors_dict = {} 
    times_dict = {}

    try:
        #create the dictionaries
        rooms_dict, instructors_dict, times_dict = get_rooms_instructors_and_times(course_info)
    except Exception as exc:
        error_message = "Unit tests failed creating dictionaries"

    #make sure there is an error when trying to insert a duplicate key
    print(error_message == "Unit tests failed creating dictionaries")

    #reset dataset back to original value
    course_info[1] = ["CSC102", 4501, "Alvarado", "TBD"]

    error_message = ""

    try:
        #create the dictionaries
        rooms_dict, instructors_dict, times_dict = get_rooms_instructors_and_times(course_info)
    except Exception as exc:
        error_message = "Unit tests failed creating dictionaries"

    #make sure this time there are no errors
    print(error_message == "")

    #make sure there are valid keys for course CSC101
    print("CSC101" in rooms_dict)
    print("CSC101" in instructors_dict)
    print("CSC101" in times_dict)

    #validate the values for the three dictionaries for course CSC101
    print(rooms_dict["CSC101"] == 3004)
    print(instructors_dict["CSC101"] == "Haynes")
    print(times_dict["CSC101"] == "TBD")

    #now test for invalid keys
    print("CSC110" not in rooms_dict)
    print("CSC110" not in instructors_dict)
    print("CSC110" not in times_dict)

#the following are helper functions used by the main() and unit_tests() routines 
#get_course_info()
#get_rooms_instructors_and_times

#this is used to get the complete course info, as an array of arrays
def get_course_info():

    #required course info, obtained from Canvas:
    #CSC101	3004	Haynes
    #CSC102	4501	Alvarado
    #CSC103	6755	Rich
    #NET110	1244	Burke
    #COM241	1411	Lee

    #note: the course meeting time is missing, so we'll just set the meeting time as to-be-determined (TBD)
    course_info = []

    #put the complete course info into an array of arrays
    course_info.append(["CSC101", 3004, "Haynes", "TBD"])
    course_info.append(["CSC102", 4501, "Alvarado", "TBD"])
    course_info.append(["CSC103", 6755, "Rich", "TBD"])
    course_info.append(["NET110", 1244, "Burke", "TBD"])
    course_info.append(["COM241", 1411, "Lee", "TBD"])

    return course_info

#this is used to get the dictionaries for course rooms, instructors and times
def get_rooms_instructors_and_times(course_info):

    rooms_dict = {}
    instructors_dict = {}
    times_dict = {}

    #loop through the course info and create a dictionary item for rooms, instructors and times
    for course_item in course_info:
        #check for duplicate keys
        if course_item[0] in rooms_dict:
            #raise an error because there should be no duplicate keys
            raise ValueError("Duplicate course,", course_item, " found.")
        #now add entries to each of the three dictionaries
        rooms_dict[course_item[0]] = course_item[1]
        instructors_dict[course_item[0]] = course_item[2]
        times_dict[course_item[0]] = course_item[3]
    
    return rooms_dict, instructors_dict, times_dict

#run the unit tests
unit_tests()

#now run the program
if __name__ == "__main__":
    main()
