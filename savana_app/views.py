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
            print("Invalid email or password")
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
            stock=request.POST.get('stock'),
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
def edit_product(request, id):
    email = request.session.get('user_email')
    user = UserRegister.objects.get(email=email)

    product = get_object_or_404(Product, id=id, user=user)

    if request.method == "POST":
        product.product_name = request.POST.get('product_name')
        product.description = request.POST.get('description')
        product.price = request.POST.get('price')
        product.stock = request.POST.get('stock')

        if request.FILES.get('product_image'):
            product.product_image = request.FILES.get('product_image')

        product.save()

        return redirect('my_products')

    return render(request, 'edit_product.html', {'product': product})
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, UserRegister

def my_products(request):
    email = request.session.get('user_email')

    if not email:
        return redirect('login')

    user = UserRegister.objects.get(email=email)

    products = Product.objects.filter(user=user)

    return render(request, 'my-products.html', {
        'products': products
    })
def delete_product(request, id):
    email = request.session.get('email')

    if not email:
        return redirect('login')

    user = UserRegister.objects.get(email=email)

    product = get_object_or_404(Product, id=id, user=user)

    product.delete()

    return redirect('my-products')
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Cart, UserRegister

def add_to_cart(request, id):
    email = request.session.get('user_email')

    if not email:
        return redirect('login')

    user = UserRegister.objects.get(email=email)

    product = get_object_or_404(Product, id=id)

    cart_item = Cart.objects.filter(
        user=user,
        product=product
    ).first()

    if cart_item:
        if cart_item.quantity < product.stock:
            cart_item.quantity += 1
            cart_item.save()
    else:
        Cart.objects.create(
            user=user,
            product=product,
            quantity=1
        )

    return redirect('cart')
def cart(request):
    email = request.session.get('user_email')

    if not email:
        return redirect('login')

    user = UserRegister.objects.get(email=email)

    cart_items = Cart.objects.filter(user=user)

    total = 0

    for item in cart_items:
        total += item.product.price * item.quantity

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })
def increase_quantity(request, id):
    item = get_object_or_404(Cart, id=id)

    if item.quantity < item.product.stock:
        item.quantity += 1
        item.save()

    return redirect('cart')
def decrease_quantity(request, id):
    item = get_object_or_404(Cart, id=id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart')
def remove_cart(request, id):
    item = get_object_or_404(Cart, id=id)
    item.delete()

    return redirect('cart')