import csv
from itertools import count
from multiprocessing import context
from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from resort_app.models import UserModel,StaffModel
from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth import login, logout, authenticate
import pymongo
from django.http import HttpResponse
from .models import UserModel, passwordToken
from django.core.mail import send_mail
import _random
import random
from django.utils import timezone
from django.contrib import messages
from .models import Category

from .forms.register import CustomUserCreationForm
from django.contrib.auth.views import LoginView
from django.contrib import messages

from .models import Category as CategoryModel, UserModel
from .forms.category import Category as CategoryForm

from .models import Room as RoomModels
from .forms.Room import Room as RoomForm


class SignUp(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'register.html'

class Login(LoginView):
    template_name = 'login.html'  
    success_url = reverse_lazy('index')

def logout(request):
    return redirect(login)


def images(request):
    return render(request,"images.html" )

def Restaurant(request):
    return render(request,"Restaurant.html" )

def test(request):
    return HttpResponse('Demo Hello')

def testHtml(request):
    demo={'name':'Vivek'}
    return render(request,"demo.html",demo)

def RoomBooking(request):
    return render(request,"RoomBooking.html")

def payment(request):
    return render(request,'payment.html')

def paymentt(request):
    return render(request,'Home.html')




def appDemoHtml(request):
    demo={'name':'vivek'}
    return render(request,"demo.html",demo) 

def index(request):
    return render(request,"index.html")

def Home(request):
    return render(request,"Home.html")

def roomm(request):
    return render(request,'room.html')

def about(request):
    return render(request,"about.html") 

def contact(request):
    return render(request,"contact.html") 

def forgotpwdPage(request):
    return render(request, "auth/forgotpwd.html")


def OTP_generate():
    # token = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
    # return token
    return str(random.randint(100000, 999999))


from django.shortcuts import render, HttpResponse
from django.core.mail import send_mail
from .models import UserModel, passwordToken
import random

def OTP_generate():
    # Generates a random 6-digit OTP
    return random.randint(100000, 999999)

def reset_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        print(email)

        user = UserModel.objects.filter(email=email).first()
        if user:
            otp = OTP_generate()
            token = passwordToken.objects.create(
                email=user.email,
                otp=otp,
            )
            token.save()
            print(otp)
            # send the otp in email
            subject = "OTP for resetting the password"
            message = f"Please verify and check the OTP for resetting the password: {otp}"
            from_email = "official.arnold.mac.2004@gmail.com"
            receivers = [user.email]  # Fix the receivers list to include user email only

            send_mail(subject, message, from_email, receivers)
            return render(request, 'auth/otp.html', {'email': user.email})
        else:
            msg = "Email does not exist!"
            return HttpResponse(msg)

    # In case it's a GET request, render the forgot password page
    return render(request, 'auth/forgotpwd.html')

def verify_otp(request, email):
    if request.method == 'POST':
        otp = request.POST['otp']
        user = passwordToken.objects.filter(email=email).first()
        email = user.email
        if user.otp == otp:
            print("OTP matched")
            return render(request, 'auth/resetpwd.html', {'email': email})
            return render(request, 'your_app/resetpwp.html', context)

        else:
            return HttpResponse("Entered OTP is not valid !! try again")

def new_password(request, email):
    if request.method == 'POST':
        password = request.POST['password']
        user = UserModel.objects.filter(email=email).first()
        pwd = make_password(password)
        chnge = UserModel.objects.filter(email=user.email).update(password=pwd)

        if chnge:
            passwordToken.objects.filter(email=email).delete()
            return HttpResponse("Password changed")
        else:
            return HttpResponse("Unable to reset password")



def viewCategory(request):
    #dictionary for initial data with
    #fields names as keys
    context ={}
    #add the dictionary during initialization
    context["categories"]=CategoryModel.objects.all()
    
    return render(request,"category/view.html",context)

def addcategory(request):
    #dictionary for initial data with
    #field names as keys
    context ={}
    
    #add the dictionary during initialization
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.add_message(request, messages.INFO, 'Successfully ')
    
        return redirect("viewCategory")
    context['form']=form
    return render(request,"category/add.html",context)
    
def deleteCategory(request, id):
    #Dictionary for initial data with fields names as keys
    context={}
    #fetch the object related to passed id
    obj = get_object_or_404(CategoryModel, id = id)
    if request.method =="GET":
        #Delete Object
        obj.delete()
        return redirect("viewCategory")
    return render(request, "category/view.html", context)

def updateCategory(request, id):
    context ={}
    #fetch the object related to passed id
    obj = get_object_or_404(CategoryModel, id = id)
    #Pass the object as instance in form
    form = CategoryForm(request.POST or None, instance = obj)
    #Save the data from the form and redirect to detail_view
    if form.is_valid():
        form.save()
        return redirect("viewCategory")
    #Add form dictionary tp context 
    context["form"] = form
    return render(request, "category/edit.html",context)
  
def bluck_upload(request):
    return render(request,"category/bulkUpload.html")

def upload_csv(request):

        uploaded_file = request.FILES['file']
        # Process the uploaded file
        return HttpResponse("File uploaded successfully!")
   
def download_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename=category.csv'

    writer = csv.writer(response)
    writer.writerow(['Title', 'Description'])

    for data in CategoryModel.objects.all():
        writer.writerow([data.title, data.description])

    return response





def viewRoom(request):
    #dictionary for initial data with
    #fields names as keys
    context ={}
    #add the dictionary during initialization
    context["Room"]=RoomModels.objects.all()
    
    return render(request,"Room/view.html",context)

def addRoom(request):
    #dictionary for initial data with
    #field names as keys
    context ={}
    
    #add the dictionary during initialization
    form = RoomForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.add_message(request, messages.INFO, 'Successfully ')
    
        return redirect("viewRoom")
    context['form']=form
    return render(request,"Room/add.html",context)
    
def deleteRoom(request, id):
    #Dictionary for initial data with fields names as keys
    context={}
    #fetch the object related to passed id
    obj = get_object_or_404(RoomModels, id = id)
    if request.method =="GET":
        #Delete Object
        obj.delete()
        return redirect("viewRoom")
    return render(request, "Room/view.html", context)

def updateRoom(request, id):
    context ={}
    #fetch the object related to passed id
    obj = get_object_or_404(RoomModels, id = id)
    #Pass the object as instance in form
    form = RoomForm(request.POST or None, instance = obj)
    #Save the data from the form and redirect to detail_view
    if form.is_valid():
        form.save()
        return redirect("viewRoom")
    #Add form dictionary tp context 
    context["form"] = form
    return render(request, "Room/edit.html",context)
  
def bluck_upload(request):
    return render(request,"room/bulkUpload.html")

# def upload_csv(request):

#         uploaded_file = request.FILES['file']
#         # Process the uploaded file
#         return HttpResponse("File uploaded successfully!")

   
def upload_csv(request):
    if request.method == "POST":
        form = upload_csv(request.POST, request.FILES)
        if form.is_valid():
            csv_file = request.FILES['csv_file']
            handle_uploaded_csv(csv_file)
            return redirect('success')  # Redirect to a success page
    else:
        form = upload_csv()

    return render(request, 'bulkUpload.html', {'form': form})

def handle_uploaded_csv(csv_file):
    # Assuming a simple handling for demonstration purposes
    decoded_file = csv_file.read().decode('utf-8')
    csv_data = csv.reader(decoded_file.splitlines())

    for row in csv_data:
        # Process each row as needed
        print(row)


   
def download_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename=room.csv'

    writer = csv.writer(response)
    writer.writerow(['rno','rtype', 'rprice'])

    for data in RoomModels.objects.all():
        writer.writerow([data.rno, data.rtype,data.rprice])

    return response





def reset_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        print(email)

        user = UserModel.objects.filter(email=email).first()
        if user:
            otp = OTP_generate()
            token = passwordToken.objects.create(
                email=user.email,
                otp=otp,
            )
            token.save()
            print(otp)
            # send the otp in email
            subject = "OTP for resetting the password"
            message = f"Please verify the OTP to reset your password: {otp}"
            from_email = "vgarambha@gmail.com"
            recievers = [user.email]  # changed to user.email

            send_mail(subject, message, from_email, recievers)
            # return HttpResponse(f"OTP SENT >>>{otp}")
            return render(request, 'auth/otp.html', {'email': user.email})

        else:
            msg = "Provide a valid email address"
            return render(request, 'auth/forgotpwd.html', {'msg': msg})  # added correct context

    # If it's a GET request, return the password reset form
    return render(request, 'auth/forgotpwd.html')
        
def verify_otp(request, email):
    if request.method == 'POST':
        otp = request.POST['otp']
        user = passwordToken.objects.filter(email=email).first()
        email = user.email
        if user.otp == otp:
            print("OTP matched")
            return render(request, 'auth/resetpwd.html', {'email': email})
        else:
            return HttpResponse("Entered OTP is not valid !! try again")

def new_password(request, email):
    if request.method == 'POST':
        password = request.POST['password']
        user = UserModel.objects.filter(email=email).first()
        pwd = make_password(password)
        chnge = UserModel.objects.filter(email=user.email).update(password=pwd)

        if chnge:
            passwordToken.objects.filter(email=email).delete()
            return HttpResponse("Password changed")
        else:
            return HttpResponse("Unable to reset password")



def adminDashboard(request):
    user_count = UserModel.objects.count()
    staff_count = StaffModel.objects.count()
    print(staff_count)
    users = UserModel.objects.all()
    print(users)
    print("Dashboard aa gya vhayyyy")
    return render(request, 'dashboard.html', {'user_count': user_count, 'users': users, 'staff_count': staff_count})

def admin_dashboard(request):
    # Your view logic here
    
    return render(request, 'resort_app/dashboard.html')

def del_user(request, req_id):
    print(req_id)
    # res = db.resort_app_usermodel.delete_one({'id' : req_id})
    res = UserModel.objects.get(id=req_id)
    res.delete()
    # check the deleted record
    print("User deleted")
    return redirect("dashboard")


def staff(request):
    staff_count = StaffModel.objects.count()
    staff = StaffModel.objects.all()
    return render(request, 'staff.html', {'staff_count': staff_count , 'staff': staff})


def add_staff(request):
    if request.method == "POST":
        firstname = request.POST['firstname']
        lastname = request.POST['lastname']
        email = request.POST['email']
        phone = request.POST['phone']
        specialization = request.POST['specialization']
        exp = request.POST['exp']
        profile = request.POST['profile']

        staff_exists = StaffModel.objects.filter(email=email).first()
        print(staff_exists)

        if staff_exists:
            return HttpResponse("Email is already in use !! try again")

        try:
            staff = StaffModel.objects.create(
                first_name=firstname,
                last_name=lastname,
                email=email,
                phone=phone,
                specialization=specialization,
                experience_years=exp,
                profile_photo=profile
            )
            staff.save()
            print("Staff created !!")
            return redirect('staff')
        except Exception as e:
            return HttpResponse(e)

def del_staff(request, req_id):
    print(req_id)
    # res = db._usermodel.delete_one({'id' : req_id})
    res = StaffModel.objects.get(id=req_id)
    res.delete()
    # check the deleted record
    print("staff deleted")
    return redirect("staff")

def update_staff(request, req_id):
    firstname = request.POST['firstname']
    lastname = request.POST['lastname']
    phone = request.POST['phone']
    specialization = request.POST['specialization']
    exp = request.POST['exp']
    print(req_id)
    try:
        data = StaffModel.objects.filter(id=req_id).update(
            first_name=firstname,
            last_name = lastname,
            phone=phone,
            specialization=specialization,
            experience_years=exp
        )
        if data:
            print("updated")
            return redirect("staff")
        else:
            return HttpResponse("Error in updating")

    except Exception as e:
        return HttpResponse(e)

def test(request):
    tests = LabTestModel.objects.all()
    print(tests)
    tests_count = LabTestModel.objects.count()
    return render(request, 'test.html' , {'tests': tests , 'test_count': tests_count})


def add_test(request):
    if request.method == "POST":
        name = request.POST['name']
        cost = request.POST['cost']
        duration = request.POST['duration']

        test_exists = LabTestModel.objects.filter(name=name).first()
        print(test_exists)

        if test_exists:
            return HttpResponse("test is already published !! try again")

        try:
            test = LabTestModel.objects.create(
                name = name,
                cost = cost,
                result_duration = duration
            )
            test.save()
            print("Test published !!")
            return redirect('test')
        except Exception as e:
            return HttpResponse(e)

def del_test(request, req_id):
    print(req_id)
    # res = db._usermodel.delete_one({'id' : req_id})
    res = LabTestModel.objects.get(id=req_id)
    res.delete()
    # check the deleted record
    print("Test removed")
    return redirect("test")

def update_test(request, req_id):
    id = request.POST['id']
    name = request.POST['name']
    cost = request.POST['cost']
    duration = request.POST['duration']
    print(name, cost, duration)
    print(req_id)
    try:
        data = LabTestModel.objects.filter(id=req_id).update(
            name = name,
            cost = cost,
            result_duration = duration
        )
        if data:
            print("updated")
            return redirect("test")
        else:
            return HttpResponse("Error in updating")
    except Exception as e:
        return HttpResponse(e)

def logout(request):
    return redirect(login)
