# from django.shortcuts import render

# # Create your views here.
# def home(request):
#     return render(request, 'ss.html')
# def index(request):
#      info = {
#           'name':'sankar',
#           'age':23,
#           'city':'chennai',
#           'hobbies':['cricket','gaming','movie watching']

# }
#      return render(request,'ss.html', info)

# from smapp.models import students
# from django.http import HttpResponse

# #create
# def add_student(request):
#      student =students.objects.create(
#           name = "modi",
#           age="28",
#           course ="java python",
#      )
#      return HttpResponse("student added")
     

# #read

# def view_student(request):
#      student = students.objects.all()

#      output=""
#      for s in student:
#           output += f" {s.name} - {s.course}-{s.age} <br>"

#      return HttpResponse (output)

# #update

# def update_student(request):
#      student =students.objects.get(id=1)
#      student.course="java"
#      student.save()

#      return HttpResponse("student updated")

# #delete

# def delete_student(request):
#      student =students.objects.get(id=1)
#      student.delete()

#      return HttpResponse("student deleted")
from django.shortcuts import redirect, render
from smapp.models import students

def add_students(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        course = request.POST.get('course')
        address = request.POST.get('address')

        # ORM create
        students.objects.create(
            name=name,
            age=age,
            course=course,
            address=address,
        )
        return redirect('students_list')
    return render(request, 'students_form.html')


def students_list(request):
    student_list = students.objects.all()
    return render(request, 'students_list.html', {'students_list': student_list})


def update_students(request, id):
    student = students.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.course = request.POST.get('course')
        student.address = request.POST.get('address')

        student.save()
        return redirect('students_list')

    return render(request, 'students_form.html', {'student': student})


# Delete
def delete_students(request, id):
    student = students.objects.get(id=id)
    student.delete()
    return redirect('students_list')

