import sqlite3

with sqlite3.connect("../db/school.db") as conn:
    cursor = conn.cursor()

    cursor.execute("""SELECT Students.name, Courses.course_name 
                    FROM Enrollments
                    JOIN Students ON Enrollments.student_id = Students.student_id
                    JOIN Courses ON Enrollments.course_id = Courses.course_id;
    """)
    result = cursor.fetchall()
    for row in result:
        print(row)

