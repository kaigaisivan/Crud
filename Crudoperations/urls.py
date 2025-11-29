from django.urls import path
from .import views
urlpatterns = [
    path('', views.index, name='index'),
    path('add/',views.create_student,name='add'),
    path('update/<int:id>/',views.update_student,name='update'),
    path('delete/<int:id>/',views.delete_student,name='delete'),
    path('register/',views.register_user,name='register'),
    path('login/',views.login_user,name='login'),
    path('logout/',views.logout_user,name='logout'),
    path('user/dashboard/', views.user_dashboard, name='user_dashboard'),
    path('home/',views.home,name='home'),

]
