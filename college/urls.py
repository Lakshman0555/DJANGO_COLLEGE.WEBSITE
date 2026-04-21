from django.urls import path
from . import views
urlpatterns = [
    path('home/',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('departments/', views.departments, name='departments'),
    path('academics/', views.academics, name='academics'),
    path('admissions/', views.admissions, name='admissions'),
    path('gurukul_facilities/', views.gurukul_facilities, name='gurukul_facilities'),
    path('achievements/', views.achievements, name='achievements'),
    path('contact/', views.contact, name='contact'),
    path('placements/', views.placements, name='placements'),
    path('students/',views.list_students,name='list_students'),
    path('',views.signup, name='signup'),
    path('login/',views.user_login,name ='login'),
]

