from django.urls import path
from . import views
 
urlpatterns = [

    path('', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('home/', views.home, name='home'),
    path('edit/<int:task_id>/', views.edit_task, name='edit_task'),
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
    path('staff/',views.staff_page, name='staff'),
    path('adminpage/',views.admin_page, name='admin'),
    #api
    path('product/',views.product_list , name='product'),
    path('product1/',views.product_create , name='product1'),
    path('put/<int:pk>/',views.product_update , name='get'),
    path('dele/<int:pk>/',views.product_delete, name='delete'),
    path('get1/<int:pk>/',views.product_detail, name='get1'),
    # mixins
    path('students/',views.StudentListCreate.as_view()),
    path('students/<int:pk>/',views.StudentDetail.as_view()),
    #filter
    path('filters/',views.product_lists)
    
    
]


# views
# from django.urls import path,include
# from rest_framework.routers import DefaultRouter
# from .views import StudentViewSet

# router = DefaultRouter()
# router.register('studentsss', StudentViewSet)


# urlpatterns = [
#      path('',include(router.urls)),
# ]
   