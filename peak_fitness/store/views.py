from django.db.models.fields import return_None
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages
from django.utils.crypto import get_random_string
from  django.core.mail import send_mail
from. models import *

# Create your views here.
def disp(request):
    return render(request,'index.html')
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import UserAdmin, Login


# REGISTER
def register(request):
    if request.method == 'POST':
        a = request.POST.get('n1')   # name
        b = request.POST.get('n2')   # email
        c = request.POST.get('n3')   # phone
        d = request.POST.get('n4')   # username
        e = request.POST.get('n5')   # password

        # check if username exists
        if Login.objects.filter(username=d).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        # save user
        data = UserAdmin.objects.create(
            username=a,
            email=b,
            ph=c,
            password=e
        )

        data1 = Login.objects.create(
            username=d,
            password=e
        )

        return render(request, 'register.html', {'success': 'Registration successful! Please login.'})

    return render(request, 'register.html')


# LOGIN
def login(request):
    if request.method == 'POST':
        u = request.POST.get('l1')
        p = request.POST.get('l2')

        try:
            data = Login.objects.get(username=u)

            if data.password == p:
                request.session['user'] = u
                return redirect('user_home')   # ✅ FIXED
            else:
                return render(request, 'register.html', {'error': 'Password is incorrect'})

        except Login.DoesNotExist:
            # admin login
            if u == 'admin' and p == '1234':
                request.session['admin'] = u
                return redirect('admin_page')
            else:
                return render(request, 'register.html', {'error': 'Username or password is incorrect'})

    return render(request, 'register.html')


# USER HOME
def user_home(request):
    if 'user' not in request.session:
        return redirect('register')

    products = Product.objects.all()

    return render(request, 'user_home.html', {
        'p1': products[0],
        'p2': products[1],
        'p3': products[2],
    })
# LOGOUT
def logout(request):
    request.session.flush()
    return redirect('register')
def profile(request):
    if 'user' in request.session:
        user=UserAdmin.objects.get(username=request.session['user'])
        return render(request,'profile.html',{'data':user})
    else:
        return redirect(login)

def logout_view(request):
    logout(request)
    return redirect('register')

# def admin_page(request):
#     if 'admin' in request.session :
#         return render(request,'admin.html')
#     return redirect(login)


def change_password(request):
    if request.method=="POST":
        u=request.POST['n1']
        p=request.POST['n2']
        n=request.POST['n3']
        try:
            data=Login.objects.get(user=u)
            if data.password==p:
                Login.objects.filter(user=u).update(password=n)
                return HttpResponse("password is change")
            else:
                return HttpResponse("invalid password or username")
        except Exception:
            return HttpResponse("username is incorrect")
    return render(request,'change_password.html')



def admin_page(request):

    if 'admin' in request.session:
        return render(request,'admin.html')
    return redirect(login)



def add_product(request):
    if 'admin' in request.session:

        if request.method == "POST":
            name = request.POST['name']
            category = request.POST['category']
            brand= request.POST['brand']
            quantity = request.POST['quantity']
            price = request.POST['price']
            image= request.FILES['image']

            Product.objects.create(
                name=name,
                category=category,
                brand=brand,
                quantity=quantity,
                price=price,
                image=image
            )

            return redirect('/add_product/')

        return render(request, 'add_product.html')

    return redirect('login')


def display_product(request):
    if 'admin' in request.session:
        products = Product.objects.all()
        return render(request, 'display_product.html', {'products': products})
    return redirect('login')


def manage_product(request):
    if 'admin' in request.session:
        products = Product.objects.all()
        print("fvbnm,")
        return render(request, 'manage_product.html', {'products': products})
    return redirect('login')



def delete(request, id):

    if 'admin' in request.session:

        product = Product.objects.get(pk=id)
        product.delete()

    return redirect(admin_page)

def update(request, id):
    if 'admin' in request.session:
        if request.method=='POST':
            print("sdfghjkfghjk")
            name = request.POST['n1']
            category = request.POST['n2']
            brand = request.POST['n3']
            quantity = request.POST['n4']
            price = request.POST['n5']
            product = Product.objects.filter(pk=id)
            product.update(name=name,category=category,brand=brand,quantity=quantity,price=price)
            print("updated")
            return redirect(manage_product)

def product_details(request):
        products = Product.objects.all()
        highlight=request.GET.get('highlight')
        return render(request, 'product_details.html', {'products': products,
        'highlight':highlight,

       })


def addcart(request, id):
    product = Product.objects.get(id=id)

    session_id = request.session.session_key
    if not session_id:
        request.session.create()
        session_id = request.session.session_key

    cart_item = Cart.objects.filter(session_id=session_id, product_id=id).first()

    if cart_item:
        cart_item.quantity = int(cart_item.quantity) + 1
        cart_item.save()
    else:
        Cart.objects.create(
            session_id=session_id,
            product_id=id,   # ✅ IMPORTANT FIX
            name=product.name,
            brand=product.brand,
            price=product.price,
            image=product.image,
            quantity=1
        )

    return redirect('checkout')

# SHOW CART PAGE
def cart(request):
    session_id = request.session.session_key
    cart_items = Cart.objects.filter(session_id=session_id)

    updated_cart = []

    for item in cart_items:
        product = Product.objects.get(id=item.product_id)

        updated_cart.append({
            "id": item.id,   # cart id
            "name": product.name,
            "price": product.price,
            "image": product.image,
            "quantity": item.quantity
        })

    return render(request, 'cart.html', {'cart': updated_cart})
def updatecart(request, id):
    if request.method == "POST":
        quantity = request.POST.get('quantity')

        cart_item = Cart.objects.get(id=id)
        cart_item.quantity = quantity
        cart_item.save()

    return redirect('cart')


from django.shortcuts import render, redirect
from .models import Cart, Product

# CHECKOUT
def checkout(request):
    session_id = request.session.session_key

    if not session_id:
        request.session.create()
        session_id = request.session.session_key

    cart_items = Cart.objects.filter(session_id=session_id)

    updated_cart = []
    total = 0

    for item in cart_items:
        product = Product.objects.get(id=item.product_id)

        item_total = float(product.price) * int(item.quantity)

        updated_cart.append({
            "id": item.id,
            "name": product.name,
            "price": product.price,
            "image": product.image,
            "quantity": item.quantity
        })

        total += item_total

    return render(request, 'checkout.html', {
        'cart': updated_cart,
        'total': total
    })


# PAYMENT
def payment(request):
    if request.method == "POST":
        total = request.POST.get('total')
        name = request.POST.get('full_name')

        return render(request, 'pay.html', {
            'total': total,
            'name': name
        })

    return redirect('checkout')

# SUCCESS PAGE (optional but needed)
def success(request):
    return render(request, "success.html")
def buy_now(request, id):
    product = Product.objects.get(id=id)

    # Get or create session
    session_id = request.session.session_key
    if not session_id:
        request.session.create()
        session_id = request.session.session_key

    # Check if item already in cart
    cart_item = Cart.objects.filter(session_id=session_id, product_id=id).first()

    if cart_item:
        # ✅ Update quantity
        cart_item.quantity += 1

        # ✅ IMPORTANT: update latest product details
        cart_item.name = product.name
        cart_item.brand = product.brand
        cart_item.price = product.price
        cart_item.image = product.image

        cart_item.save()

    else:
        # ✅ Create new cart item
        Cart.objects.create(
            session_id=session_id,
            product_id=product.id,
            name=product.name,
            brand=product.brand,
            price=product.price,
            image=product.image,
            quantity=1
        )

    # ✅ Redirect to checkout
    return redirect('checkout')
def index(request):
    products = Product.objects.all()

    return render(request, 'index.html', {
        'p1': products[0],
        'p2': products[1],
        'p3': products[2],
    })

def remove_cart(request, id):
    Cart.objects.get(id=id).delete()
    return redirect('cart')

def view_users(request):
    if 'admin' in request.session:
        users = UserAdmin.objects.all()
        return render(request, 'users.html', {'users': users})
    return redirect(login)

def contact(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        subject = request.POST.get('subject')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Save to database
        Contact.objects.create(
            first_name=first_name,
            last_name=last_name,
            subject=subject,
            email=email,
            message=message
        )


    return render(request, 'contact.html')

def admin_contact(request):
    data = Contact.objects.all()
    return render(request, 'admin_contact.html', {'data': data})

def update_profile(request):

    if 'user' in request.session:

        userr = UserAdmin.objects.get(user=request.session['user'])

        if request.method == "POST":
            userr.name = request.POST['name']
            userr.age = request.POST['age']
            userr.email = request.POST['email']
            userr.ph = request.POST['ph']
            userr.save()

            return redirect(profile)

        return render(request, 'update_profile.html', {'data': userr})

    return redirect(login)
def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            u = UserAdmin.objects.get(email=email)
        except:
            messages.info(request,"Email id not registered")
            return redirect(forgot_password)
        # Generate and save a unique token
        token = get_random_string(length=4)
        PasswordReset.objects.create(user=u, token=token)

        # Send email with reset link
        reset_link = f'http://127.0.0.1:8000/reset/{token}'
        try:
            send_mail('Reset Your Password', f'Click the link to reset your password: {reset_link}','settings.EMAIL_HOST_USER', [email],fail_silently=False)
            # return render(request, 'emailsent.html')
        except:
            messages.info(request,"Network connection failed")
            return redirect(forgot_password)

    return render(request, 'forgot.html')

#reset password
def reset_password(request, token):
    # Verify token and reset the password
    password_reset = PasswordReset.objects.get(token=token)
    # usr = user.objects.get(id=password_reset.user_id)
    if request.method == 'POST':
        new_password = request.POST.get('newpassword')
        repeat_password = request.POST.get('cpassword')
        if repeat_password == new_password:
            u = password_reset.user.username
            Login.objects.filter(username=u).update(password=make_password(new_password))

            # password_reset.user.password=new_password
            # password_reset.user.save()
            # # password_reset.delete()
            return redirect(profile)
    return render(request, 'reset.html',{'token':token})

def add_wishlist(request, id):

    if 'user' not in request.session:
        return redirect(login)

    user = UserAdmin.objects.get(user=request.session['user'])
    product = Product.objects.get(id=id)


    Wishlist.objects.get_or_create(user=user, product=product)

    return redirect('products')

def add_wishlist(request, id):

    if 'user' not in request.session:
        return redirect(login)

    user = UserAdmin.objects.get(username=request.session['user'])
    product = Product.objects.get(id=id)


    Wishlist.objects.get_or_create(user=user, product=product)

    return redirect('product')

def wishlist(request):

    if 'user' not in request.session:
        return redirect(login)

    user = UserAdmin.objects.get(username=request.session['user'])

    data = Wishlist.objects.filter(user=user)

    return render(request, 'wishlist.html', {'data': data})

def remove_wishlist(request, id):

    if 'user' not in request.session:
        return redirect(login)

    Wishlist.objects.get(id=id).delete()

    return redirect(wishlist)

def order(request):
    if 'user' not in request.session:
        return redirect(login)

    user = UserAdmin.objects.get(user=request.session['user'])
    cart_items = Cart.objects.filter(user=user)

    for item in cart_items:
        product = Product.objects.get(name=item.name)

        product.quantity -= item.quantity
        product.save()

        Order.objects.create(
            user=user,
            product=product,
            quantity=item.quantity,
            amount=item.price * item.quantity
        )

    cart_items.delete()

    return render(request, 'success.html')

def myorder(request):
    if 'user' not in request.session:
        return redirect('login')

    username = request.session.get('user')
    user = UserAdmin.objects.filter(username=username).first()

    if not user:
        return redirect('login')

    data = Order.objects.filter(user=user)

    return render(request, 'my_orders.html', {'data': data})
def delivery_register(request):
    if request.method == "POST":

        # GET VALUES FROM FORM
        n = request.POST.get('n1')
        e = request.POST.get('n2')
        p = request.POST.get('n3')
        l = request.POST.get('n4')
        u = request.POST.get('n5')
        pw = request.POST.get('n6')

        # DEBUG (optional)
        print(request.POST)

        # CHECK EMPTY
        if not all([n, e, p, l, u, pw]):
            return render(request, 'delivery_register.html', {
                'error': 'All fields required'
            })

        # CHECK USERNAME
        if DeliveryBoy.objects.filter(username=u).exists():
            return render(request, 'delivery_register.html', {
                'error': 'Username already exists'
            })

        # SAVE DATA
        DeliveryBoy.objects.create(
            name=n,
            email=e,
            ph=p,
            license_no=l,
            username=u,
            password=make_password(pw)
        )

        return render(request, 'delivery_login.html', {
            'success': 'Registered Successfully'
        })

    return render(request, 'delivery_register.html')
def delivery_login(request):
    if request.method == "POST":
        u = request.POST['l1']
        p = request.POST['l2']

        try:
            data = DeliveryBoy.objects.get(username=u)

            if check_password(p, data.password):

                if data.status != "Accepted":
                    return render(request, 'delivery_login.html', {'error': 'Wait for admin approval'})

                request.session.flush()
                request.session.create()

                request.session['delivery'] = data.id

                return redirect('delivery_home')

            else:
                return render(request, 'delivery_login.html', {'error': 'Wrong password'})

        except DeliveryBoy.DoesNotExist:
            return render(request, 'delivery_login.html', {'error': 'User not found'})

    return render(request, 'delivery_login.html')
def delivery_home(request):
    if 'delivery' in request.session:
        return render(request, 'delivery_home.html')
    return redirect('delivery_login')
def delivery_list(request):
    if 'admin' in request.session:
        data = DeliveryBoy.objects.all()
        return render(request, 'delivery_list.html', {'data': data})
    return redirect(login)
def accept_delivery(request, id):
    if 'admin' in request.session:
        DeliveryBoy.objects.filter(id=id).update(status='Accepted')
        return redirect(delivery_list)
    return redirect(login)


def reject_delivery(request, id):
    if 'admin' in request.session:
        DeliveryBoy.objects.filter(id=id).update(status='Rejected')
        return redirect(delivery_list)
    return redirect(login)

def add_review(request, id):
    if 'user' not in request.session:
        return redirect('login')

    user = UserAdmin.objects.get(username=request.session['user'])
    product = Product.objects.get(id=id)

    if request.method == "POST":
        review_text = request.POST['review']
        rating = request.POST['rating']

        Review.objects.create(
            user=user,
            product=product,
            review=review_text,
            rating=rating
        )

        return redirect('view_reviews', id=id)   # ✅ FIXED

    return render(request, 'add_review.html', {'product': product})


def view_reviews(request, id):
    product = Product.objects.get(id=id)
    reviews = Review.objects.filter(product=product)

    return render(request, 'view_reviews.html', {
        'product': product,
        'reviews': reviews
    })


def reviews(request, id):   # ✅ MUST EXIST
    product = Product.objects.get(id=id)

    return render(request, 'reviews.html', {
        'product': product
    })
def delivery_logout(request):
    request.session.flush()
    return redirect('login')