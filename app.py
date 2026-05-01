from flask import render_template, request, redirect, url_for, flash
from sqlalchemy.exc import SQLAlchemyError
from db_setup import app, db, Student, Department, Course, Section, Enrollment



@app.route('/', methods=['GET', 'POST'])
def student_report():
    #Sanitize inputs 
    if request.method == 'POST':
        student_name = request.form.get('student_name', '').strip()
        major = request.form.get('major', '').strip()
        grade = request.form.get('grade', '').strip()
    #make sure GPA isnt outside of the allowed range
        try:
            gpa = float(request.form.get('gpa'))
            if gpa < 0 or gpa > 4:
                raise ValueError
        except (TypeError, ValueError):
            gpa = None
    #make sure none of the fields are null
        if not student_name or not major or not grade or not gpa:
            flash('Student name, major, and grade are required.', 'error')
            return redirect(url_for('student_report'))
    #atomicity. Make sure it either commits or rollback
        try:
            with db.session.begin():
                new_student = Student(student_name=student_name, major=major,grade=grade,gpa=gpa)
                db.session.add(new_student)

            flash('Student added', 'success')

        except SQLAlchemyError:
            db.session.rollback()
            flash('Database error while adding student.', 'error')

        return redirect(url_for('student_report'))

    #No raw SQL to protect against injection
    min_gpa = request.args.get('min_gpa')
    max_gpa = request.args.get('max_gpa')
    major_filter = request.args.get('major', '').strip()
    grade_filter = request.args.get('grade', '').strip()

    query = Student.query

    if min_gpa:
        try:
            min_gpa_value = float(min_gpa)
            if min_gpa_value < 0 or min_gpa_value > 4:
                raise ValueError
        except ValueError:
            flash('Minimum GPA must be between 0 and 4.', 'error')
            return redirect(url_for('student_report'))

        query = query.filter(Student.gpa >= min_gpa_value)

    if max_gpa:
        try:
            max_gpa_value = float(max_gpa)
            if max_gpa_value < 0 or max_gpa_value > 4:
                raise ValueError
        except ValueError:
            flash('Maximum GPA must be between 0 and 4.', 'error')
            return redirect(url_for('student_report'))

        query = query.filter(Student.gpa <= max_gpa_value)

    if major_filter:
        query = query.filter(Student.major == major_filter)

    if grade_filter:
        query = query.filter(Student.grade == grade_filter)

    students = query.order_by(Student.student_name).all()

    #dyanmic dropdowns
    majors = [
        m[0]
        for m in db.session.query(Student.major).distinct().order_by(Student.major).all()
        if m[0]
    ]

    grades = [
        g[0]
        for g in db.session.query(Student.grade).distinct().order_by(Student.grade).all()
        if g[0]
    ]

    return render_template('student_report.html', students=students, majors=majors, grades=grades)


#update student
@app.route('/update_student/<int:student_id>', methods=['POST'])
def update_student(student_id):
    student_name = request.form.get('student_name', '')
    major = request.form.get('major', '')
    grade = request.form.get('grade', '')

#gpa validation
    try:
        gpa = float(request.form.get('gpa'))
        if gpa < 0 or gpa > 4:
            raise ValueError
    except (TypeError, ValueError):
        gpa = None

    if not student_name or not major or not grade or not gpa:
        flash('Student name, major, and grade are required.', 'error')
        return redirect(url_for('student_report', edit_id=student_id))
#atomicity
    try:
        with db.session.begin():
            student = Student.query.get_or_404(student_id)
            student.student_name = student_name
            student.major = major
            student.grade = grade
            student.gpa = gpa

        flash('Student updated', 'success')

    except SQLAlchemyError:
        db.session.rollback()
        flash('Database error while updating student.', 'error')

    return redirect(url_for('student_report'))

#delete. similar to above
@app.route('/delete_student/<int:student_id>', methods=['POST'])
def delete_student(student_id):
    try:
        with db.session.begin():
            student = Student.query.get_or_404(student_id)
            db.session.delete(student)

        flash('Student deleted', 'success')

    except SQLAlchemyError:
        db.session.rollback()
        flash('Database error while deleting student.', 'error')

    return redirect(url_for('student_report'))


#enrollment report
@app.route('/student_details')
def student_details():
    try:
        department_filter = int(request.args.get('department_id'))
    except (TypeError, ValueError):
        department_filter = None
    try:
        course_filter = int(request.args.get('course_id'))
    except (TypeError, ValueError):
        course_filter = None
    try:
        student_filter = int(request.args.get('student_id'))
    except (TypeError, ValueError):
        student_filter = None

    query = db.session.query(Student, Department, Course, Section, Enrollment).join(Enrollment, Student.student_id == Enrollment.student_id
    ).join( Section, Enrollment.section_id == Section.section_id
    ).join(Course, Section.course_id == Course.course_id
    ).join(Department, Student.major == Department.department_name)

    if department_filter:
        query = query.filter(Department.department_id == department_filter)
    if course_filter:
        query = query.filter(Course.course_id == course_filter)
    if student_filter:
        query = query.filter(Student.student_id == student_filter)

    report_rows = query.order_by(Student.student_name, Course.course_name, Section.section_id).all()

    departments = Department.query.order_by(Department.department_name).all()
    courses = Course.query.order_by(Course.course_name).all()
    students = Student.query.order_by(Student.student_name).all()

    return render_template('student_details.html',report_rows=report_rows,departments=departments,courses=courses,students=students)

#student profile
@app.route('/student/<int:student_id>')
def student_profile(student_id):
    student = Student.query.get_or_404(student_id)

    enrollments = db.session.query(Enrollment,Section,Course
    ).join(Section, Enrollment.section_id == Section.section_id
    ).join(Course, Section.course_id == Course.course_id
    ).filter(Enrollment.student_id == student_id
    ).order_by(Course.course_name, Section.section_id).all()

    return render_template('student_profile.html', student=student, enrollments=enrollments)


if __name__ == '__main__':
    app.run(debug=True)