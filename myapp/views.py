from django.shortcuts import render
from .serializers import CourseSerializer
from .models import Course
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Course

@api_view(["GET"])
def all_course(request):
    course_data=Course.objects.all()
    Courseserializer_obj=CourseSerializer(course_data,many=True)
    course_json_data=Courseserializer_obj.data
    return Response(course_json_data)


@api_view(["GET"])
def single_course(request,id):
    data=Course.objects.get(course_id=id)
    Courseserializer_obj=CourseSerializer(data,many=False)
    course_json_data=Courseserializer_obj.data
    return Response(course_json_data)


@api_view(["DELETE"])
def delete_course(request,id):
    data=Course.objects.get(course_id=id)
    data.delete() 
    return Response('course has been deleted')


@api_view(["POST"])
def addcourse(request):
    print(request.data)
    courseserializer_obj=CourseSerializer(data=request.data)
    print(courseserializer_obj.is_valid())
    if courseserializer_obj.is_valid():
        courseserializer_obj.save()
        return Response("data has been saved")
    return Response(courseserializer_obj.errors)


@api_view(["PUT"])
def updatecourse(request,id):
    print(request.data)
    course_obj=Course.objects.get(course_id=id)
    courseserializer_obj=CourseSerializer(data=request.data,instance=course_obj,partial=False)
    print(courseserializer_obj.is_valid())
    if courseserializer_obj.is_valid():
        courseserializer_obj.save()
        return Response("data has been saved")
    return Response(courseserializer_obj.errors)