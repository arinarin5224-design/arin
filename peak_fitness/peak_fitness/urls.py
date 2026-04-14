"""
URL configuration for peak_fitness project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from store import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='home'),
    path('',views.disp),
    path('',views.profile),
    path('reg',views.register,name='register'),
    path('log',views.login,name='login'),
    path('user_home/', views.user_home, name='user_home'),
    path('logout/', views.logout, name='logout'),

    path('ad',views.admin_page),

    path('add_product/',views.add_product),
    path('display_product/',views.display_product),
    path('manage_product/',views.manage_product),
    path('update/<int:id>',views.update),
    path('delete/<int:id>',views.delete),
    path('product/',views.product_details, name='product'),
    path('cart/<int:id>/', views.cart, name='cart'),
    path('addcart/<int:id>/',views.addcart,name='addcart'),
    path('updatecart/<int:id>/',views.updatecart,name='updatecart'),
    path('checkout/',views.checkout,name='checkout'),
    path('users/',views.view_users,name='view_users'),
    path('contact/', views.contact, name='contact'),
    path('admin_contact/',views.admin_contact,name='admin_contact'),
    path('myorder/',views.myorder,name='myorder'),
    path('myorder/', views.myorder, name='myorder'),
    path('success/', views.order, name='success'),
    path('payment/', views.payment, name='payment'),
    path('forgot',views.forgot_password,name="forgot"),
    path('update_profile/', views.update_profile, name='update_profile'),
    path('forgot',views.forgot_password,name="forgot"),
    path('users/', views.view_users, name='view_users'),
    path('remove_cart',views.remove_cart,name='remove_cart'),
    path('wishlist/',views.wishlist,name='wishlist'),
    path('add_wishlist/<int:id>/', views.add_wishlist, name='add_wishlist'),
    path('remove_wishlist/<int:id>/', views.remove_wishlist, name='remove_wishlist'),
    path('reset/<token>',views.reset_password,name='reset_password'),
    path('delivery_register/', views.delivery_register, name='delivery_register'),
    path('delivery_login/', views.delivery_login, name='delivery_login'),
    path('delivery_home/', views.delivery_home, name='delivery_home'),
    path('delivery_list/', views.delivery_list, name='delivery_list'),
    path('accept_delivery/<int:id>/', views.accept_delivery),
    path('reject_delivery/<int:id>/', views.reject_delivery),
    path('reviews/<int:id>/', views.reviews, name='reviews'),
    path('add_review/<int:id>/', views.add_review, name='add_review'),
    path('view_reviews/<int:id>/', views.view_reviews, name='view_reviews'),
    path('delivery_logout/', views.delivery_logout, name='delivery_logout'),
    path('buy_now/<int:id>/', views.buy_now, name='buy_now'),
]
if settings.DEBUG:
    urlpatterns +=static(settings.MEDIA_URL,
                         document_root=settings.MEDIA_ROOT)