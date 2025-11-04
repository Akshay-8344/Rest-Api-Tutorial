from django.core.serializers import serialize
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, Http404
from django.template.context_processors import request
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.views import APIView
from students.models import Student
from employee.models import Employees
from .serializers import StudentSerializer, EmployeesSerializers
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework import mixins,generics, viewsets
from .paginations import CustomPagination
from employee.filters import EmployeeFilter

# BLOGS
from blogs.models import Blog, Comment
from blogs.serializers import BlogSerializer, CommentSerializer
from rest_framework.filters import SearchFilter, OrderingFilter


# FUNCTION BASED VIEW

# Manual serialization
# def studentsView(request):
        # students = Student.objects.all()
        # students_list = list(students.values())
        # return JsonResponse(students_list, safe=False)

# **********************************************************************************************************************

@api_view(['GET', 'POST'])
def studentsView(request):
    if request.method == "GET":
        students = Student.objects.all()
        serializer = StudentSerializer(students, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def studentDetailView(request, pk):
    try:
        student = Student.objects.get(pk= pk)
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = StudentSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status= status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


#***********************************************************************************************************************

# CLASS BASED VIEW

# class EmployeesView(APIView):
#     def get(self, request):
#         employees = Employees.objects.all()
#         serializer = EmployeesSerializers(employees, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#
#     def post(self, request):
#         serializer = EmployeesSerializers(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
# class EmployeeDetailView(APIView):
#     def get_object(self, pk):
#         try:
#             return Employees.objects.get(pk=pk)
#         except Employees.DoesNotExist:
#             raise Http404
#
#     def get(self, request, pk):
#         employee = self.get_object(pk)
#         serializer = EmployeesSerializers(employee)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#
#     def put(self, request, pk):
#         employee = self.get_object(pk)
#         serializer = EmployeesSerializers(employee, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request, pk):
#         employee = self.get_object(pk)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

# **********************************************************************************************************************


# MIXIN MODELS
#
# class EmployeesView(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
#     queryset = Employees.objects.all()
#     serializer_class = EmployeesSerializers
#
#     def get(self, request):
#         return self.list(request)
#
#     def post(self, request):
#         return self.create(request)
#
#
# class EmployeeDetailView(mixins.RetrieveModelMixin, mixins.UpdateModelMixin,mixins.DestroyModelMixin, generics.GenericAPIView):
#     queryset = Employees.objects.all()
#     serializer_class = EmployeesSerializers
#
#     def get(self, request, pk):
#         return self.retrieve(request,pk)
#
#
#     def put(self, request, pk):
#         return self.update(request, pk)
#
#     def delete(self, request, pk):
#         return self.destroy(request, pk)
#
# **********************************************************************************************************************
#
# GENERIC METHOD
#
# class EmployeesView(generics.ListCreateAPIView):
#     queryset = Employees.objects.all()
#     serializer_class = EmployeesSerializers
#
#
# class EmployeeDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Employees.objects.all()
#     serializer_class = EmployeesSerializers
#     lookup_field = 'pk'


# **********************************************************************************************************************

# VIEW_SETS CLASSES

# class EmployeesViewSet(viewsets.ViewSet):
#     def list(self, request):
#         queryset = Employees.objects.all()
#         serializer = EmployeesSerializers(queryset, many=True)
#         return Response(serializer.data)
#
#     def create(self, request):
#         serializer = EmployeesSerializers(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def retrieve(self, request, pk=None):
#         employee = get_object_or_404(Employees, pk=pk)
#         serializer = EmployeesSerializers(employee)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#
#     def update(self, request, pk=None):
#         employee = get_object_or_404(Employees, pk=pk)
#         serializer = EmployeesSerializers(employee, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request, pk=None):
#         employee = get_object_or_404(Employees, pk=pk)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

# **********************************************************************************************************************

# MODEL_VIEW_SETS CLASSES

class EmployeesViewSet(viewsets.ModelViewSet):
    queryset = Employees.objects.all()
    serializer_class = EmployeesSerializers

    # for custom pagination
    pagination_class = CustomPagination

    # for filtering
    filter_backends = [DjangoFilterBackend]
    #  custom filter class
    filterset_class = EmployeeFilter        # Default filterset =  filterset_fields = ['description']



# **********************************************************************************************************************

# NESTED SERIALIZERS

class BlogsView(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer

    # search filter for searching contents and order filter for order the content in ascending or descending order
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['blog_title', 'blog_body']
    ordering_fields = ['id', 'blog_title']



class CommentsView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer


class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    lookup_field = 'pk'


class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    lookup_field = 'pk'







