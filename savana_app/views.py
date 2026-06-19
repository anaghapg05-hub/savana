from pyexpat.errors import messages

from django.shortcuts import render,redirect
def index(request):
    return render(request, 'index.html')

# Create your views here.
from .models import UserRegister
from django.contrib import messages

def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        profile_pic = request.FILES.get('profile_pic')
        print(name, email, password, profile_pic)

        if UserRegister.objects.filter(email=email).exists():
            print("Email already exists")
            messages.error(request, "Email already exists")

            return render(request, 'register.html')

        UserRegister.objects.create(
                name=name,
                email=email,
                password=password,
                profile_pic=profile_pic
            )
        print("User registered successfully")
        messages.success(request, "Registration successful")
        return redirect('login')

        
        

    return render(request, 'register.html')
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = UserRegister.objects.get(email=email, password=password)
            print("User logged in successfully")

            request.session['user_email'] = user.email

            return redirect('home')

        except UserRegister.DoesNotExist:
            return render(request, 'login.html', {
                'error': 'Invalid email or password'
            })

    return render(request, 'login.html')
from django.shortcuts import render, get_object_or_404
from .models import UserRegister

from django.shortcuts import render, redirect
from .models import UserRegister

def profile(request):
    email = request.session.get('user_email')
    print(email)

    if not email:
        return redirect('login')  # redirect if not logged in

    user = UserRegister.objects.get(email=email)

    return render(request, 'profile.html', {'user': user})
def home(request):
    return render(request, 'home.html')
from django.shortcuts import render, redirect
from .models import UserRegister

def edit_profile(request):
    email = request.session.get('user_email')


    if not email:
        return redirect('login')

    user = UserRegister.objects.get(email=email)

    if request.method == "POST":
        user.name = request.POST.get('name')
        user.email = request.POST.get('email')

        if request.FILES.get('profile_pic'):
            user.profile_pic = request.FILES.get('profile_pic')

        user.save()

        request.session['user_email'] = user.email

        return redirect('profile')

    return render(request, 'edit.profile.html', {'user': user})
from django.shortcuts import render, redirect
from .models import UserRegister, Product

def add_product(request):
    email = request.session.get('user_email')

    if not email:
        return redirect('login')

    user = UserRegister.objects.get(email=email)

    if request.method == "POST":
        Product.objects.create(
            user=user,
            product_name=request.POST['product_name'],
            description=request.POST['description'],
            price=request.POST['price'],
            product_image=request.FILES['product_image']
        )

        return redirect('product_list')

    return render(request, 'add_product.html')
def product_list(request):
    email = request.session.get('user_email')
    print(email)

    if not email:
        return redirect('login')

    user = UserRegister.objects.get(email=email)

    products = Product.objects.filter(user=user)

    return render(request, 'product_list.html', {
        'products': products
    })