def student_info(name, course="Computer Science", *args, **kwargs):
    print("Name:", name)
    print("Course:", course)
    print("Args:", args)
    print("Kwargs:", kwargs)
student_info("Eric", "IT")
student_info(name="Daniela", course="Engineering")
student_info("Maria")
student_info("John", "Data Science", 21, "Year 2", university="ARDHI", city="DSM")


