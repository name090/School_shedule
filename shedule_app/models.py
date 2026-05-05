from django.db import models

class Subject(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Subject: {self.name}"
    
class Teacher(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

    def __str__(self):
        return f"Teacher: {self.name}"
    
class Classroom(models.Model):
    name = models.CharField(max_length=15)
    year = models.IntegerField()

    def __str__(self):
        return f"Classroom: {self.name}"
    
class Student(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    class_group = models.ForeignKey(Classroom, on_delete=models.CASCADE)

    def __str__(self):
        return f"Student: {self.name}"
    
class Schedule(models.Model):
    class_group = models.ForeignKey(Classroom, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    day_of_week = models.CharField(max_length=10)
    number_of_lesson = models.IntegerField()

    def __str__(self):
        return f"{self.day_of_week} - {self.number_of_lesson}. {self.subject} - {self.class_group} - {self.teacher}"
    
class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student} - {self.subject}: {self.grade}"