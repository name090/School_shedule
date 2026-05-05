from django.contrib import admin
from .models import Subject, Teacher, Classroom, Student, Schedule, Grade

admin.site.register(Subject)
admin.site.register(Teacher)
admin.site.register(Classroom)
admin.site.register(Student)
admin.site.register(Schedule)
admin.site.register(Grade)
