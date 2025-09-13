from django.urls import path
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LoginView
from . import views
from .views import SignUp
from .views import *
from .views import upload_csv, download_csv
urlpatterns=[
    path('',views.Home),
    path('demoHtml/',views.appDemoHtml),
    path('roomm/',views.roomm,name="roomm"),
    path('register/',views.SignUp.as_view(),name='register'),
    path('login/',auth_views.LoginView.as_view(template_name = 'login.html'),name='login'),
    path('Home/',views.Home, name= "Home"),
    path('index/',views.index, name= "index"),
    path('contact/',views.contact, name= "contact"),
    path('about/',views.about, name= "about"),
    path('images/',views.images, name= "images"),
    path('Restaurant/',views.Restaurant, name= "Restaurant"),
    path('logout/',auth_views.LoginView.as_view(template_name = 'Home.html'),name='logout'),
    path('viewcategory/',views.viewCategory,name="viewCategory"),
    path('addcategory/',views.addcategory,name="addCategory"),
    path('deleteCategory/<id>',views.deleteCategory,name="deleteCategory"),
    path('updateCategory/<id>',views.updateCategory,name="updateCategory"),
    path('bulkUpload/',views.bluck_upload,name="bulkUpload"),
    path('upload_csv/',views.upload_csv,name='upload_csv'),
    path('download_csv/',views.download_csv,name='download_csv'),


    path('Room',views.viewRoom,name="Room"),
    path('viewRoom/',views.viewRoom,name="viewRoom"),
    path('addRoom/',views.addRoom,name="addRoom"),
    path('deleteRoom/<id>',views.deleteRoom,name="deleteRoom"),
    path('updateRoom/<id>',views.updateRoom,name="updateRoom"),

    path('dashboard/', adminDashboard, name=("dashboard")),

    path("reset/", reset_password,  name="reset_password"),
    path("forgotpassword/", forgotpwdPage, name="forgotpassword"),
    path("verify_otp/<str:email>", verify_otp, name="verify_otp"),
    path("newpassword/<str:email>", new_password, name="newpassword"),

    path("RoomBooking/", RoomBooking, name="RoomBooking"),
    path("payment/", payment, name="payment"),
    path("paymentt/", paymentt, name="paymentt"),
    
    
    path('adminDashboard/', views.adminDashboard, name='admin_dashboard'),

    path('dashboard/', adminDashboard, name=("dashboard")),
    path("logout/", logout,  name="logout"),
    path("staff/", staff, name="staff"),
    path("staffadd/",add_staff , name="addstaff"),
    path("deluser/<req_id>", del_user, name="del_user"),
    path("updatestaff/<req_id>", update_staff, name="update_staff"),
    path("delstaff/<req_id>", del_staff, name="del_staff"),
    path("deltest/<req_id>", del_test, name="del_test"),
    path("updatetest/<req_id>", update_test, name="update_test"),
    path("addtest", add_test, name="add_test"),
    path("test/", test, name="test")


]