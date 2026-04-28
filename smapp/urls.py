
from django.urls import path
from . import views

urlpatterns = [
    # path("home/",views.home,name="home"),


    # path("index/",views.index,name="index"),
    # path("add_student/",views.add_student,name="add_stuednt"),
    # path("view_student/",views.view_student,name="view_student"),
    # path("update_student/",views.update_student,name="update_student"),
    # path("delete_student",views.delete_student,name="delete_student"),
   ath('add/', views.add_students,name='add_students'),
    path('list/',views.students_list,name='students_list'), p
    path('update/<int:id>/',views.update_students,name='update_students'),
    path('delete/<int:id>/',views.delete_students,name='delete_students')
]