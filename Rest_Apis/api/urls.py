from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

# FOR VIEW_SETS CLASSES
router = DefaultRouter()
router.register('employees', views.EmployeesViewSet, basename='employees')


urlpatterns = [
    path('students/', views.studentsView),
    path('students/<int:pk>/', views.studentDetailView),

    # path('employees/', views.EmployeesView.as_view()),
    # path('employees/<int:pk>/', views.EmployeeDetailView.as_view()),

    # FOR VIEW_SETS  CLASSES
    path('', include(router.urls)),

    # FOR BLOG APP
    path('blogs/', views.BlogsView.as_view()),
    path('comments/', views.CommentsView.as_view()),
    path ('blogs/<int:pk>/', views.BlogDetailView.as_view() ),
    path('comments/<int:pk>/', views.CommentDetailView.as_view()),

]
