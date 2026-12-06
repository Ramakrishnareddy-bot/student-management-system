from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login
from .models import Student,  Attendance,  Marks
from django.utils import timezone
from django.contrib.auth import logout

def home(request):
    return render(request, 'students/home.html')

def register(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        if password == confirm_password:
            User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            return render(request, 'students/login.html')
        else:
            messages.error(request, 'password does not match')

    return render(request, 'students/register.html')

def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return render(request, 'students/dashboard.html')

        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'students/login.html')

def dashboard(request):
    total_students = Student.objects.count()
    recent_students = Student.objects.order_by('-id')[:5]
    present_today = Attendance.objects.filter(
        date=timezone.localdate(),
        status='Present'
    ).count()
    absent_today = Attendance.objects.filter(
    date=timezone.localdate(),
    status='Absent'
    ).count()
    total_marks = Marks.objects.count()

    return render(request, 'students/dashboard.html',{'total_students': total_students, 
        'recent_students': recent_students, 'present_today': present_today, 'absent_today': absent_today,  'total_marks': total_marks})

def add_student(request):
    if request.method == 'POST':
        roll_number = request.POST.get('roll_number')
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        department = request.POST.get('department')
        date_of_birth = request.POST.get('date_of_birth')

        Student.objects.create(
            roll_number=roll_number,
            name=name,
            email=email,
            phone=phone,
            department=department,
            date_of_birth=date_of_birth

        )
        return redirect('dashboard')
    
    return render(request, 'students/add_student.html')

def read_student(request):
    students = Student.objects.all()
    return render(request, 'students/read_student.html', {
        'students': students
    })

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('read_student')

def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.roll_number = request.POST.get('roll_number')
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.department = request.POST.get('department')
        student.date_of_birth = request.POST.get('date_of_birth')
        student.save()
        return redirect('read_student')

    return render(request, 'students/update_student.html', {'student': student})



def mark_attendance(request):

    if request.method == 'POST':

        student_id = request.POST.get('student')
        date = request.POST.get('date')
        status = request.POST.get('status')

        Attendance.objects.create(
            student_id=student_id,
            date=date,
            status=status
        )

        return redirect('mark_attendance')

    students = Student.objects.all()

    return render(request, 'students/mark_attendance.html', {
        'students': students
    })


def view_attendance(request):

    attendance_records = Attendance.objects.all().order_by('-date')

    return render(request, 'students/view_attendance.html', {
        'attendance_records': attendance_records
    })


def add_marks(request):
    students = Student.objects.all()
    if request.method == 'POST':
        student_id = request.POST.get('student')
        subject = request.POST.get('subject')
        exam_name = request.POST.get('exam_name')
        marks_obtained = request.POST.get('marks_obtained')
        total_marks = request.POST.get('total_marks')
        exam_date = request.POST.get('exam_date')

        Marks.objects.create(
            student_id=student_id,
            subject=subject,
            exam_name=exam_name,
            marks_obtained=marks_obtained,
            total_marks=total_marks,
            exam_date=exam_date
        )

        return redirect('add_marks')

    return render(request, 'students/add_marks.html', {
        'students': students
    })

def view_marks(request):
    marks_records = Marks.objects.all().order_by('-id')
    for record in marks_records:
        if record.total_marks > 0:
            record.percentage = (
                record.marks_obtained / record.total_marks
            ) * 100
            record.result = (
                'Pass' if record.percentage >= 35 else 'Fail'
            )
        else:
            record.percentage = 0
            record.result = 'Not Available'

    return render(request, 'students/view_marks.html', {
        'marks_records': marks_records
    })

def update_marks(request, id):
    marks = get_object_or_404(Marks, id=id)
    students = Student.objects.all()
    if request.method == 'POST':
        marks.student_id = request.POST.get('student')
        marks.subject = request.POST.get('subject')
        marks.exam_name = request.POST.get('exam_name')
        marks.marks_obtained = request.POST.get('marks_obtained')
        marks.total_marks = request.POST.get('total_marks')
        marks.exam_date = request.POST.get('exam_date')
        marks.save()

        return redirect('view_marks')

    return render(request, 'students/update_marks.html', {
        'marks': marks,
        'students': students
    })


def delete_marks(request, id):
    marks = get_object_or_404(Marks, id=id)
    if request.method == 'POST':
        marks.delete()

    return redirect('view_marks')


def logout_view(request):
    logout(request)
    return redirect('login_view')