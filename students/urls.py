from django.urls import path
from students import api_fbv, api_generic

urlpatterns = [
    path('fbv/students/', api_fbv.student_list_create, name="student_list_create"),
    path('fbv/students/<int:pk>/', api_fbv.student_detail_update_delete, name="student_detail_update_delete"),

    path('fbv/courses/', api_fbv.course_list_create, name="course_list_create"),
    path('fbv/courses/<int:pk>/', api_fbv.course_detail_update_delete, name="course_detail_update_delete"),

    path('generic/students/', api_generic.StudentListCreate.as_view(), name="generic_student_list_create"),
    path('generic/students/<int:pk>/', api_generic.StudentRetrieveUpdateDestroy.as_view(),
         name="generic_student_retrieve_update_destroy"),

    path('generic/courses/', api_generic.CourseListCreate.as_view(), name="generic_course_list_create"),
    path('generic/courses/<int:pk>/', api_generic.CourseRetrieveUpdateDestroy.as_view(),
         name="generic_course_retrieve_update_destroy"),
]
