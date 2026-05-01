from db_setup import app, db, Department, Student, Course, Section, Enrollment

with app.app_context():
    Enrollment.query.delete()
    Section.query.delete()
    Student.query.delete()
    Course.query.delete()
    Department.query.delete()


    d1 = Department(department_name="Computer Science")
    d2 = Department(department_name="Mathematics")
    d3 = Department(department_name="Physics")
    d4 = Department(department_name="English")
    d5 = Department(department_name="Biology")

    db.session.add_all([d1, d2, d3, d4, d5])
    db.session.commit()


    c1 = Course(course_name="CS 348")
    c2 = Course(course_name="MA 162")
    c3 = Course(course_name="ENG 101")
    c4 = Course(course_name="BIO 201")

    db.session.add_all([c1, c2, c3, c4])
    db.session.commit()


    s1 = Section(course_id=c1.course_id, time="MWF 10:00 AM")
    s2 = Section(course_id=c2.course_id, time="TTH 1:00 PM")
    s3 = Section(course_id=c3.course_id, time="MWF 2:00 PM")
    s4 = Section(course_id=c1.course_id, time="MWF 2:00 PM")
    s5 = Section(course_id=c3.course_id, time="T 5:00 PM")

    db.session.add_all([s1, s2, s3, s4, s5])
    db.session.commit()


    st1 = Student(student_name="Alice Johnson", major="Computer Science", grade="Sophomore", gpa=3.8)
    st2 = Student(student_name="Bob Smith", major="Mathematics", grade="Freshman", gpa=3.5)
    st3 = Student(student_name="Charlie Brown", major="Physics", grade="Junior", gpa=3.7)
    st4 = Student(student_name="Henry Kim", major="English", grade="Senior", gpa=2.1)
    st5 = Student(student_name="Tom Holland", major="Computer Science", grade="Freshman", gpa=2.34)
    st6 = Student(student_name="Samantha Jones", major="Biology", grade="Junior", gpa=4.0)

    db.session.add_all([st1, st2, st3,st4,st5,st6])
    db.session.commit()

    e1 = Enrollment(student_id=st1.student_id, section_id=s1.section_id)
    e2 = Enrollment(student_id=st2.student_id, section_id=s2.section_id)
    e3 = Enrollment(student_id=st3.student_id, section_id=s3.section_id)
    e4 = Enrollment(student_id=st1.student_id, section_id=s2.section_id)
    e5 = Enrollment(student_id=st4.student_id, section_id=s3.section_id)
    e6 = Enrollment(student_id=st5.student_id, section_id=s1.section_id)
    e7 = Enrollment(student_id=st5.student_id, section_id=s4.section_id)
    e8 = Enrollment(student_id=st6.student_id, section_id=s5.section_id)
    e9 = Enrollment(student_id=st2.student_id, section_id=s3.section_id)
    e10 = Enrollment(student_id=st3.student_id, section_id=s2.section_id)
    e11 = Enrollment(student_id=st4.student_id, section_id=s5.section_id)
    e12 = Enrollment(student_id=st6.student_id, section_id=s4.section_id)
    e13 = Enrollment(student_id=st1.student_id, section_id=s4.section_id)
    e14 = Enrollment(student_id=st2.student_id, section_id=s5.section_id)

    db.session.add_all([e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14])
    db.session.commit()