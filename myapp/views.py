from django.shortcuts import render, redirect
from .models import Register
from django.shortcuts import get_object_or_404

def register(request):
    if request.method == "POST":
        fullname = request.POST.get('fullname')
        emailid = request.POST.get('emailid')
        password = request.POST.get('password')
        confirmpassword = request.POST.get('confirmpassword')
        contact = request.POST.get('contact')
        address = request.POST.get('address')
        image = request.FILES.get('image')

        # check if password does not match
        if password != confirmpassword:
            return render(request, "register.html", {"Error": "Password not match!"})

        # check if email already registered
        if Register.objects.filter(emailid=emailid).exists():
            return render(request, "register.html", {"Error": "Email already registered"})

        # print debug info
        print(fullname, emailid, password, contact, address, image)

        # create user record
        Register.objects.create(
            fullname=fullname,
            emailid=emailid,
            password=password,
            confirmpassword=confirmpassword,
            contact=contact,
            address=address,
            image=image
        )
        return redirect('home')

    return render(request, "register.html")


def home(request):
    reg = Register.objects.all()
    return render(request, 'home.html', {'register': reg})

def edit_user(request,id):
    ed = get_object_or_404(Register,id=id)

    if request.method == "POST":
        ed.fullname = request.POST.get('fullname')
        ed.emailid = request.POST.get('emailid')
        ed.password = request.POST.get('password')
        ed.confirmpassword = request.POST.get('confirmpassword')
        ed.contact = request.POST.get('contact')
        ed.address = request.POST.get('address')
        if request.FILES.get('image'):
            ed.image = request.FILES.get('image')
        ed.save()
        return redirect('home')
    return render(request, 'home.html', {'edit_user':ed})


def delete_user (requst,id):
    dele = get_object_or_404(Register,id=id)

    dele.delete()
    return redirect ('home')


