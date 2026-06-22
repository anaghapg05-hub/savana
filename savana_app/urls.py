from django.urls import path
from.import views
urlpatterns = [
    path('', views.index, name='index'),
    path('index/', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('profile/', views.profile, name='profile'),
    path('home/', views.home, name='home'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('add-product/', views.add_product, name='add_product'),
    path('products/', views.product_list, name='product_list'),
    path('edit_product/<int:id>/', views.edit_product, name='edit_product'),
    path('my-products/', views.my_products, name='my_products'),
    path('delete-product/<int:id>/', views.delete_product, name='delete_product'),
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('increase-quantity/<int:id>/', views.increase_quantity, name='increase_quantity'),
    path('decrease-quantity/<int:id>/', views.decrease_quantity, name='decrease_quantity'),
    path('remove-cart/<int:id>/', views.remove_cart, name='remove_cart'),
]
