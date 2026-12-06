from django.db import models
 
class Student(models.Model):
    roll_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    department = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    admission_date = models.DateField(auto_now_add=True)
 
    def __str__(self):
        return self.name

class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )
    date = models.DateField()
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )

    class Meta:
        unique_together = ('student', 'date')
    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"
    

class Marks(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )
    subject = models.CharField(max_length=100)
    exam_name = models.CharField(max_length=100)
    marks_obtained = models.FloatField()
    total_marks = models.FloatField()
    exam_date = models.DateField()

    def __str__(self):
        return f"{self.student.name} - {self.subject}"

    