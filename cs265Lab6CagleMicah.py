# Sample dict of the gen ed categories and corresponding courses
genEdCategories = {"Creativity and Innovation" : ["ART-133", "ART-291", "ENG-105", "GSWS-210", "MUS-330"],
                   "Communication and Expression": ["ARTH-204", "ARTH-205", "BA-450", "BI-130", "MUS-311"],
                   "Equity, Diversity, and Inclusion": ["ART-450", "ENG-214", "ES-220", "GSWS-312","MUS-205"],
                   "Inquiry and Analysis": ["GSWS-300", "ES-200", "ENG-280", "BI-101", "COMM-482"],
                   "Numerical Literacy": ["CS-200", "MTH-111", "CS-346", "STAT-243z"],
                   "Purposeful Learning": ["WR-121Z","WR-122Z", "WR-123"],
                   "Uncategorized": []}

# Sample transcript of unorganized courses
transcript = ( "    MTH-111, Pre-calculus, 4, COMPLETED    ",
    "  WR-121z, Composition I, 3, Completed   ",
    "  WR-122z,  Composition II, 3, incomplete   ",
    "     GSWS-210, Violence Prevention, 4, completed")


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


def auditCredits(studentBins):
    """
    This function will calculate total completed credits per Gen Ed category using the studentBins. 
    
    Parameter:
    studentBins (dict): keys: (str) Gen Ed category names (+uncategorized) and values: (list) course dicts containging keys:"code", "name", "credits", and "status".
    
    Returns:
    A dict with keys as Gen Ed category names and values as the total completed credits for each category.
    """
    # Initialize dict to hold total completed credits per category
    completedCredits = {"Creativity and Innovation" : 0,
                   "Communication and Expression": 0,
                   "Equity, Diversity, and Inclusion": 0,
                   "Inquiry and Analysis": 0,
                   "Numerical Literacy": 0,
                   "Purposeful Learning": 0,
                   "Uncategorized": 0}
    # Loop through each category and calculate total completed credits
    for category, courses in studentBins.items():
        totalCredits = 0
        for course in courses:
            if course["status"] == "COMPLETED":
                totalCredits += course["credits"]
                completedCredits[category] = totalCredits
            else:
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
    binnedDict = {"Creativity and Innovation" : [],
                   "Communication and Expression": [],
                   "Equity, Diversity, and Inclusion": [],
                   "Inquiry and Analysis": [],
                   "Numerical Literacy": [],
                   "Purposeful Learning": [],
                   "Uncategorized": []}
    #Initialize Parsed Courses List
    parsedCourse = []
    #Loop through each course, parse and put in designated bin
    for string in transcript:
        parsedCourse.append(parseCourseRecord(string))
    for course in parsedCourse:
        if course["status"] == "COMPLETED":
            category = getGenEdCategory(course["code"], genEdMap)
            courseCodeAndCredits = (course["code"], course["credits"])
            binnedDict[category].append(courseCodeAndCredits)
            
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
    a dict: keys: Ged Ed categories, values: courses in corresponding category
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



# writeGenEdBins(studentID, courseBins)

# edit main to call these funcitons


"""---------------------------------------------Break Line For Clarity----------------------------------------------------"""


    
def main(genEdCategories, transcript):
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
    print(readGenEdMapping("C:/Users/Player1/Downloads/TabGenEdMapping.tsv"))



main(genEdCategories, transcript)