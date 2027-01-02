courses = (("Python", 800), ("Java", 1200), ("HTML", 500), ("Data Science", 2000))
budget = 1000
for course_name, fee in courses:
    if fee <= budget:
        print(course_name, fee)
