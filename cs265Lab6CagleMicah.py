# Sample dict of the gen ed categories and corresponding courses
# genEdCategories = {"Creativity and Innovation" : ["ART-133", "ART-291", "ENG-105", "GSWS-210", "MUS-330"],
#                    "Communication and Expression": ["ARTH-204", "ARTH-205", "BA-450", "BI-130", "MUS-311"],
#                    "Equity, Diversity, and Inclusion": ["ART-450", "ENG-214", "ES-220", "GSWS-312","MUS-205"],
#                    "Inquiry and Analysis": ["GSWS-300", "ES-200", "ENG-280", "BI-101", "COMM-482"],
#                    "Numerical Literacy": ["CS-200", "MTH-111", "CS-346", "STAT-243z"],
#                    "Purposeful Learning": ["WR-121Z","WR-122Z", "WR-123"],
#                    "Uncategorized": []}

# # Sample transcript of unorganized courses
# transcript = ( "    MTH-111, Pre-calculus, 4, COMPLETED    ",
#     "  WR-121z, Composition I, 3, Completed   ",
#     "  WR-122z,  Composition II, 3, incomplete   ",
#     "     GSWS-210, Violence Prevention, 4, completed")


"""---------------------------------------------^^^ Samples above ^^^^----------------------------------------------------"""
"""---------------------------------------------Functions Below vvvvvv----------------------------------------------------"""


def parseCourseRecord(listOfCourses):
    """ 
    This function will format a single course string into a structured dict. 
    
    Parameter:
    listOfCourses (list): A list of strings of unorganized course information
    
    Returns:
    parsedList: a list of dicts: keys of "code", "name", "credits", and "status" and values are the corresponding information from the parameters.
    """
    parsedList = []
    for course in listOfCourses:
        courseList = course.split(",")
        if len(courseList) > 3:
            if courseList[4] in  ("1", "2", "3", "4"):
                codeAndName = courseList[2].split("-")
                courseDict1 = {"code": codeAndName[0].strip().upper(), "name": codeAndName[1].strip(), "credits": int(courseList[4].strip()), "status": courseList[6].strip().upper()}
            else:
                continue
            parsedList.append(courseDict1)

    return parsedList
    
    
"""---------------------------------------------Break Line For Clarity----------------------------------------------------"""    


def getGenEdCategory(courseCode, genEdMapping):
    """
    This function will determine which Gen Ed category a course belongs to. 
    
    Parameters:
    courseCode (str): the parsed course code from the transcript.
    genEdMapping (dict): a dict of gen ed categories and corresponding course titles.
    
    Returns:
    The category name (str)
    """
    
    for category, course in genEdMapping.items():
        if courseCode in course:
            return category
        else:
            continue


"""---------------------------------------------Break Line For Clarity----------------------------------------------------"""


def auditCredits(genEdMappings):
    """
    This function will calculate total completed credits per Gen Ed category using the studentBins. 
    
    Parameter:
    studentBins (dict): keys: (str) Gen Ed category names (+uncategorized) and values: (list) course dicts containging keys:"code", "name", "credits", and "status".
    
    Returns:
    A dict with keys as Gen Ed category names and values as the total completed credits for each category.
    """
    # Initialize dict to hold total completed credits per category
    completedCredits = {"Creativity & Innovation (CI)" : 0,
                   "Communication & Expression (CE)": 0,
                   "Numerical Literacy (NL)": 0,
                   "Purposeful Learning (PL)": 0,
                   "Inquiry & Analysis (IA)": 0,
                   "Equity, Diversity, and Inclusion (EDI)": 0,
                   "Uncategorized": 0}
    # Loop through each category and calculate total completed credits
    for category in genEdMappings:
        totalCredits = 0
        for course in genEdMappings[category]:
            totalCredits += course[1]
            completedCredits[category] = totalCredits
    return completedCredits


"""---------------------------------------------Break Line For Clarity----------------------------------------------------"""


def binStudentCourses(transcript, genEdMap): # 
    """
    This function will group completed courses into lists under their respective Gen Ed category keys.
    
    Parameters:
    transcript (list of dicts): The parsed course record of the student where the items are dicts: keys: identifers, values: corresponding identifiers
    genEdMapping (dict): keys: categories, values: list of courses corresponding to the category
    
    Returns:
    A dict where keys: Ged Ed categories, values: lists are ("course code (str)", "credits (int)")
    """
    #Initialize dict
    binnedDict = {}
    #Initialize Parsed Courses List
    for course in transcript:
        if course["status"] == "COMPLETED":
            category = getGenEdCategory(course["code"], genEdMap)
            if category == None:
                category = "Uncategorized (N/A)"
            courseCodeAndCredits = (course["code"], course["credits"])
            binnedDict.setdefault(category, set()).add(courseCodeAndCredits)
            
    return binnedDict
        
        
"""-----------------------------------------Break Line For Lab 7 Functions------------------------------------------------"""


# readStudentTranscript(filename)
def readStudentTranscript(filename):
    """
    This function will read the student transript and put each line as a string in a list
    
    Parameter:
    filename: the name of the .csv file containing the student's transcript
    
    Returns:
    transcript (list): a list of strings
    """
    inputFile = open(filename, "r")
    # loop through each line and save into transcript
    transcript = []
    for line in inputFile:
        transcript.append(line)
    inputFile.close()

    return transcript


"""-----------------------------------------Break Line For Lab 7 Functions------------------------------------------------"""


# readGenEdMapping(filename)
def readGenEdMapping(filename):
    """
    This function will read the file containing the Gen Ed mappings and sort the data it into a useable format
    
    Parameter:
    filename: the path to the Gen Ed .csv file
    
    Returns:
    a dict: keys: Ged Ed categories, values:(list) courses(str) in corresponding category
    """

    inputFile = open(filename, "r")
    # loop through each line and save value
    coursesAndCategories = []
    for line in inputFile:
        coursesAndCategories.append(line)
    inputFile.close()


    #sort into useable format
    useableDict = {}
    for course in coursesAndCategories:
        splitCourses = course.split("\t")
        if splitCourses[0] != "Prefix": # Skips the first line
            if "/" in splitCourses[1]: # Checks if the course number has a / in it. (ie. 202/211)
                courseNumbers = splitCourses[1].split("/")
                for number in courseNumbers:
                    useableDict.setdefault(splitCourses[3], []).append(f"{splitCourses[0].strip().upper()} {number.strip().upper()}")
            elif "/" in splitCourses[0]: # Checks if the prefix has a / in it. (ie. ARTH/MUS)
                coursePrefix = splitCourses[0].split("/")
                for prefix in coursePrefix:
                    useableDict.setdefault(splitCourses[3], []).append(f"{prefix.strip().upper()} {splitCourses[1].strip().upper()}")

            else:
                useableDict.setdefault(splitCourses[3], []).append(f"{splitCourses[0].strip().upper()} {splitCourses[1].strip().upper()}")
        else:
            continue

    return useableDict


"""---------------------------------------------Break Line For Clarity----------------------------------------------------"""

# writeGenEdBins(studentID, courseBins)
def writeGenEdBins(studentID, courseBins, auditedBins):
    """
    This function will write the binned data to a file named with the student's ID number
    
    Parameters:
    studentID (str): the student's id number
    courseBins (dict): keys (str): categories, values (list of str): courses taken corresponding to the category
    
    Returns:
    None
    """
    #Create a new file
    with open(f"{studentID}GenEdMappings.txt", "w", encoding="utf-8") as file: 
        for category in courseBins:
            sortedCourses = sorted(courseBins[category])

            if category == "Creativity & Innovation (CI)":
                
                file.write(f"Creativity & Innovation (CI): {auditedBins['Creativity & Innovation (CI)']} total credits.\n")
                file.write(f"\tCourse: \tCredits:\n")
                for course in sortedCourses:
                    file.write(f"\t{course[0]}: \t{course[1]}\n")

            if category == "Communication & Expression (CE)":
                file.write(f"\n\nCommunication & Expression (CE): {auditedBins['Communication & Expression (CE)']} total credits.\n")
                file.write(f"\tCourse: \tCredits:\n")
                for course in sortedCourses:
                    file.write(f"\t{course[0]}: \t{course[1]}\n")

            if category == "Numerical Literacy (NL)":
                file.write(f"\n\nNumerical Literacy (NL): {auditedBins['Numerical Literacy (NL)']} total credits.\n")
                file.write(f"\tCourse: \tCredits:\n")
                for course in sortedCourses:
                    file.write(f"\t{course[0]}: \t{course[1]}\n")

            if category == "Purposeful Learning (PL)":
                file.write(f"\n\nPurposeful Learning (PL): {auditedBins['Purposeful Learning (PL)']} total credits.\n")
                file.write(f"\tCourse: \tCredits:\n")
                for course in sortedCourses:
                    file.write(f"\t{course[0]}: \t{course[1]}\n")

            if category == "Inquiry & Analysis (IA)":
                file.write(f"\n\nInquiry & Analysis (IA): {auditedBins['Inquiry & Analysis (IA)']} total credits.\n")
                file.write(f"\tCourse: \tCredits:\n")
                for course in sortedCourses:
                    file.write(f"\t{course[0]}: \t{course[1]}\n")

            if category == "Equity, Diversity, and Inclusion (EDI)":
                file.write(f"\n\nEquity, Diversity, and Inclusion (EDI): {auditedBins['Equity, Diversity, and Inclusion (EDI)']} total credits.\n")
                file.write(f"\tCourse: \tCredits:\n")
                for course in sortedCourses:
                    file.write(f"\t{course[0]}: \t{course[1]}\n")

        uncategorizedCoursesSorted = sorted(courseBins['Uncategorized (N/A)'])
        file.write(f"\n\nUncategorized (N/A):\n")
        file.write(f"\tCourse: \tCredits:\n")
        for course in uncategorizedCoursesSorted:
            file.write(f"\t{course[0]}: \t{course[1]}\n")


"""---------------------------------------------Break Line For Clarity----------------------------------------------------"""


    
def main():
    """ 
    Runs tests at the moment.
    
    Parameters: (for testing, not sure if needed for final submission)
    genEdCategories (dict): A sample dict of gen ed categories and corresponding course titles
    transcript (tuple): A sample transcript of unorganized course strings
    
    No returns
    """
    # # Initialize empty list to hold parsed courses
    # parsedCourse = []
    # # Loop though each course and parse
    # for course in transcript:
    #     parsedCourse.append(parseCourseRecord(course))
        
    # #print for testing
    # print(parsedCourse)
    
    
    
    
    # # Initialize empty dict to hold courses organized by category
    # categorizedCourses = {}
    # # Loop through each course and determine the gen ed category
    # for course in parsedCourse:
    #     category = getGenEdCategory(course["code"], genEdCategories)
    #     if category is None:
    #         category = "Uncategorized"
        
        # # Print the course code for testing purposes
        # print(f"Course Code: {course['code']}, Category: {category}")
        
    #     # Puts each course into a dict with the key as the category and the value as a list of courses in that category
    #     if category not in categorizedCourses:
    #         categorizedCourses[category] = []
    #         categorizedCourses[category].append(course)

    #     else:
    #         categorizedCourses[category].append(course)
        
    # # # Print the categorized courses for testing purposes
    # # print(categorizedCourses)
    
    
    # # Audit Credits (printed for testing)
    # print(auditCredits(categorizedCourses))
    
    
    #print the function for testing
    # Advisor will have to copy and paste the filepath rather than just the filename due to my own limitations
    # vvvvv will be updated in final to take an input
    # parseThis = readStudentTranscript("C:/Users/Player1/Downloads/940555555.csv")
    # print(parseCourseRecord(parseThis))

    #Test for reading Ged Ed Mapping
    #print(readGenEdMapping("C:/Users/Player1/Downloads/TabGenEdMapping.tsv"))





    """This would be the final main()... minus the hardcoded filepaths. I just don't know how to find the file from just the name. """
    # Introduction to user
    print("\nHello! Welcome to the Course Auditor program written by Micah Cagle.")
    print("This program will help you with understanding which Gen Ed categories your student has completed.")
    print("\nStep 1: Download necesssary files:")
    print("\t***IMPORTANT***")
    print("\tPlease download the current Gen Ed Mapping file as a '.tsv' file.")
    print("\tThen download your student's transcript as a '.csv' file.")
    print("\nStep 2: Place both files in the same folder as this program.")
    genEdFileLocation = input("\nStep 3: Type in the name of the Gen Ed Mapping file (including the '.tsv' extension): ")
    studentTranscriptFileLocation = input("Step 4: Type in the name of the student transcript file (including the '.csv' extension): ")
    studentID = input("Step 5: Type in the student's ID number (no spaces): ")
    # read the gen ed file
    genEdCategories = readGenEdMapping(genEdFileLocation)
    
    # read the student transcript
    transcript = readStudentTranscript(studentTranscriptFileLocation)

    # parse the transcript
    parsedCourse = parseCourseRecord(transcript)

    # bin courses
    binnedCourses = binStudentCourses(parsedCourse, genEdCategories)

    # audit bins
    auditedCredits = auditCredits(binnedCourses)
    
    writeGenEdBins(studentID, binnedCourses, auditedCredits)
    print(f"\n\nThe Gen Ed Mappings have been written to a file named '{studentID}GenEdMappings.txt' in the same folder as this program.")


main()