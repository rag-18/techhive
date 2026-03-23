from django.shortcuts import render
from django.db.models import Q
from django.shortcuts import render,redirect
from .models import *
from django.http import HttpResponseRedirect, HttpResponse
from django.contrib import messages
import requests as rs
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
# Create your views here.

def search_youtube_videos(query, limit=5):
    options = Options()
    options.add_argument("--headless")  # Run Chrome in headless mode
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
    driver.get(search_url)

    time.sleep(5)  # Wait for page to fully load

    video_elements = driver.find_elements(By.XPATH, '//a[@id="thumbnail"]')

    embedded_urls = []
    for video in video_elements[:limit]:
        video_url = video.get_attribute("href")
        if video_url and "watch?v=" in video_url:
            video_id = video_url.split("watch?v=")[-1].split("&")[0]  # Extract correct video ID
            embedded_urls.append(f"https://www.youtube.com/embed/{video_id}")

    driver.quit()
    return embedded_urls if embedded_urls else ["No results found."]



def index(request):
    
    return render(request, 'common/index.html')

def customer_home(request):
    property = Product.objects.all()

    # Build dict: product_id → first image filename only
    first_images = {}
    for img in Images.objects.all():
        if img.product_id not in first_images:
            first_images[img.product_id] = img.image  # just the first one per product

    return render(request, 'customer/custhome.html', {
        'data': property,
        'images': Images.objects.all(),   # still needed for cusdetails etc
        'first_images': first_images,
    })

def login(request):
    msg=''
    if request.method == 'POST':
        username = request.POST['email']
        password = request.POST['password']
        check1=User.objects.filter(username=username).exists()
        if check1:
            user = User.objects.get(username=username)
            if user.check_password(password) and user.is_active:
                if user.usertype == 'Customer':
                    request.session['user'] = user.id
                    return redirect('/custhome')
                elif user.usertype == 'Manager' and user.is_active:
                    request.session['user'] = user.id
                    return redirect('/manghome')
                elif user.usertype == 'Admin':
                    request.session['user'] = user.id
                    return redirect('/adminhome')
                else:
                    msg='Invalid User'
            else:
                msg='Invalid Password or User is Blocked'
        else:
            msg= 'Invalid User'
    return render(request, 'common/login.html',{'msg':msg})

def userregistration(request):
    msg=""
    if request.method == 'POST':
        username = request.POST['name']
        password = request.POST['password']
        phone = request.POST['phone']
        email = request.POST['email']
        address = request.POST['address']
        image = request.FILES['image']
        check1 = User.objects.filter(username=email).exists()
        check2 = Customer.objects.filter(phone=phone).exists()
        if check1:
            msg="User Already Exists"
        elif check2:
            msg="Phone Number Already Exists"
        else:
            user = User.objects.create_user(username=email,email=email,password=password,usertype='Customer')
            reg=Customer.objects.create(user=user,phone=phone,address=address,email=email,username=username,image=image)
            user.save()
            reg.save()
            msg= 'User Registered Successfully'
            return redirect('login')

    return render(request, 'common/userregister.html',{'msg':msg})

def managerregistration(request):
    msg=""
    if request.method == 'POST':
        username = request.POST['name']
        password = request.POST['password']
        phone = request.POST['phone']
        email = request.POST['email']
        address = request.POST['address']
        image = request.FILES['image']
        pan = request.POST['pancard']
        check1 = User.objects.filter(username=email).exists()
        check2 = Reviewer.objects.filter(phone=phone).exists()
        if check1:
            msg=request, 'User Already Exists'
        elif check2:
            msg= 'Phone Number Already Exists'
        else:
            user = User.objects.create_user(username=email,email=email,password=password,usertype='Manager')
            reg=Reviewer.objects.create(user=user,phone=phone,address=address,email=email,username=username,image=image,pan=pan)
            user.save()
            reg.save()
            msg= 'User Registered Successfully'
            return redirect('login')
    return render(request, 'common/managerregister.html',{'msg':msg})

def manager_home(request):
    return render(request, 'manager/manghome.html')

def admin_home(request):
    return render(request, 'admin/adminhome.html')

def add_property(request):
    msg=''
    products = Product.objects.all()
    if request.POST:
        name = request.POST.get('name')
        price = request.POST.get('price')
        description = request.POST.get('description')
        category = request.POST.get('category')
        ram = request.POST.get('ram')
        processor = request.POST.get('processor')
        storage = request.POST.get('storage')
        display = request.POST.get('display')
        camera = request.POST.get('camera')
        battery = request.POST.get('battery')
        warranty = request.POST.get('warranty')
        company = request.POST.get('company')
        product = Product.objects.create(name=name,price=price,description=description,category=category,ram=ram,processor=processor,storage=storage,display=display,camera=camera,battery=battery,warranty=warranty,company=company)
        product.save()
        msg=name+' Added Successfully'
        
        
    return render(request, 'admin/addproperty.html',{'msg':msg,'data':products})

def adminimages(request):
    msg=''
    pid = request.GET.get('pid')
    product = Product.objects.get(id=pid)
    imgs=Images.objects.filter(product=product)
    if request.POST:
        image = request.FILES['name']
        img = Images.objects.create(product=product,image=image)
        img.save()
        msg='Image Added Successfully'
    
    return render(request, 'admin/adminimages.html',{'msg':msg,'data':imgs,'product':product})


def pdelete(request):
    msg=''
    pid = request.GET.get('pid')
    product = Product.objects.get(id=pid)
    try:
        product.delete()
        msg=product.name + " Deleted"
    except:
        msg="Deletion Failed"
    
    return redirect('/addproperty')

def pdeleteimg(request):
    msg=''
    pid = request.GET.get('pid')
    product = Images.objects.get(id=pid)
    try:
        product.delete()
        msg=product.name + " Deleted"
    except:
        msg="Deletion Failed"
    
    return redirect('/adminimages')
    
def cartremove(request):
    msg=''
    pid = request.GET.get('pid')
    product = Cart.objects.get(id=pid)
    try:
        product.delete()
        msg=product.product.name + " Deleted"
    except:
        msg="Deletion Failed"
    
    return redirect('/cart')

def cusdetails(request):
    msg = ''
    pid = request.GET.get('pid')
    product = Product.objects.get(id=pid)
    user = Customer.objects.get(user__id=request.session['user'])
    imgs = Images.objects.filter(product=product)
    feedbacks = Productfeedback.objects.filter(product=product)
    valid_ratings = [int(f.rating) for f in feedbacks if str(f.rating).isdigit()]
    avg_rating = round(sum(valid_ratings) / len(valid_ratings), 1) if valid_ratings else 0
    video_links = []
    if request.POST:
        count = request.POST.get('count')
        cart = Cart.objects.create(user=user, product=product, quantity=count, total=product.price * int(count))
        cart.save()
        msg = 'Product Added to Cart'
    query = product.name
    video_urls = search_youtube_videos(query)
    for url in video_urls:
        video_links.append(url)
    return render(request, 'customer/cusdetails.html', {
        'msg': msg,
        'data': imgs,
        'd': product,
        'feedbacks': feedbacks,
        'links': video_links,
        'avg_rating': avg_rating,
    })

def cart(request):
    user = Customer.objects.get(user__id=request.session['user'])
    carts = Cart.objects.filter(Q(user=user) and Q(status='Cart'))
    subtotal = 0
    for i in carts:
        subtotal = subtotal + int(i.total)
        i.save()
    return render(request, 'customer/cart.html',{'data':carts,'subtotal':subtotal})

def compare(request):
    allproducts = Product.objects.all()
    product1 = None
    product2 = None
    
    if request.POST and 'search1' in request.POST:
       pid = request.POST.get('search1')
       pid = pid.split(':')[1]
       request.session['pid1'] = pid
       try:
           product2 = Product.objects.get(id=request.session['pid2'])
       except:
             pass 
       product1 = Product.objects.get(id=pid)
    if request.POST and 'search2' in request.POST:
       pid2 = request.POST.get('search2')
       pid2 = pid2.split(':')[1]
       request.session['pid2'] = pid2
       try:
           product1 = Product.objects.get(id=request.session['pid1'])
       except:
             pass 
       product2 = Product.objects.get(id=pid2)
    return render(request, 'customer/compare.html',{'data':allproducts,'product1':product1,'product2':product2})


def mangproducts(request):
    products = Product.objects.all()
    return render(request,"manager/mangproducts.html",{'data':products})


def mangreview(request):
    allproducts = Product.objects.all()
    user = Reviewer.objects.get(user__id=request.session['user'])
    msg=""
    data1 = Review.objects.filter(user=user)
    if request.POST:
        pid = request.POST.get('search1')
        comment = request.POST.get('title')
        review = request.POST.get('review')
        rating = request.POST.get('rating')
        pid = pid.split(':')[1]
        product = Product.objects.get(id = pid)
        rev=Review.objects.create(user=user,comment=comment,review=review,rating=rating,product=product)
        rev.save()
        msg="Review Added"
        
    return render(request,"manager/mangreview.html",{'data':allproducts,"msg":msg,"data1":data1})


def reviewmedia(request):
    pid = request.GET['pid']
    review = Review.objects.get(id=pid)
    reviewdata = Reviewmedia.objects.filter(review = review)
    if request.POST:
        media = request.FILES['media']
        ftype = str(media).split('.')
        if ftype[1] == 'mp4'  or ftype[1] == 'mkv' :
            rev= Reviewmedia.objects.create(review = review,video=media)
            rev.save()
        else:
            rev= Reviewmedia.objects.create(review = review,image=media)
            rev.save()
        
        
    return render(request,"manager/reviewmedia.html",{'data':reviewdata,"review":review})

def productreviews(request):
    pid = request.GET['pid']
    review = Review.objects.filter(product__id=pid)
    reviewmedias=Reviewmedia.objects.all()
    return render(request,"customer/productreviews.html",{'review':review,'reviewmedias':reviewmedias})

def technews(request):
    if request.POST:
        search = request.POST['search']
        response = rs.get(f'https://newsapi.org/v2/everything?q={search}&apiKey=d8d7834030fb4b2f949807cced7919cc')
    else:
        response = rs.get('https://newsapi.org/v2/everything?q=Tech&apiKey=d8d7834030fb4b2f949807cced7919cc')
    if response.status_code == 200:
        data = response.json()  
        data = data['articles'] 
    else:
        print('Failed to fetch data:', response.status_code)
    return render(request, "common/technews.html",{"data":data})

def purchase(request):
    user = Customer.objects.get(user__id=request.session['user'])
    carts = Cart.objects.filter(Q(user=user) and Q(status='Cart'))
    total=0
    msg=""
    for i in carts:
        total+=i.total
    if request.POST:
        card=request.POST['cnumb']
        card=str(card)[-4:]
        payment=Purchase.objects.create(user=user,card=card)
        payment.save()
        for i in carts:
            i.status="Paid"
            i.purchase=payment
            i.save()
        return redirect('/cart')

    return render(request,"customer/payment.html",{'data':carts,"total":total,"msg":msg})

def userreport(request):
    user = Customer.objects.get(user__id=request.session['user'])
    payments = Cart.objects.filter(Q(user=user)).exclude(status='Cart')
    feed = Productfeedback.objects.filter(user=user)
    return render(request, "customer/cusreport.html", {
        "data": payments,
        "feed": feed,
        "cols_orders": ["Product", "Qty", "Unit Price", "Total", "Warranty", "Card", "Status", "Date", "Action"],
        "cols_feed":   ["Product", "Rating", "Comment", "Date", "Delete"],
    })

def adminreport(request):
    payments = Cart.objects.all()
    return render(request,"admin/adminreport.html",{"data":payments})

def send(request):
    pid=request.GET['pid']
    cart = Cart.objects.get(id=pid)
    cart.status="Packed and Send"
    cart.save()
    return redirect('/adminreport')

def usersend(request):
    pid=request.GET['pid']
    cart = Cart.objects.get(id=pid)
    cart.status="Delivered"
    cart.save()
    return redirect('/userreport')

def feedback(request):
    pid=request.GET['pid']
    product = Product.objects.get(id=pid)
    user = Customer.objects.get(user__id=request.session['user'])
    if request.POST:
        comment=request.POST['comment']
        rating=request.POST['rating']
        feed=Productfeedback.objects.create(user=user,product=product,comment=comment,rating=rating)
        feed.save()
        return redirect('/userreport')
    


    return render(request,"customer/feedback.html")

def feeddelete(request):
    pid=request.GET['pid']
    cart = Productfeedback.objects.get(id=pid)
    cart.delete()
    return redirect('/userreport')

def qna(request):
    user = Customer.objects.get(user__id=request.session['user'])
    data=Qna.objects.all().order_by('-id')
    msg=""
    if request.POST:
        question=request.POST['question']
        q=Qna.objects.create(user=user,question=question)
        q.save()
        msg="Question Posted"
    return render(request,'customer/qna.html',{'msg':msg,"data":data})

def mrequest(request):
    user = Reviewer.objects.get(user__id=request.session['user'])
    data=Qna.objects.all().order_by('-id')
    msg=""
    if request.POST:
        answer=request.POST['answer']
        qid=request.POST['qid']
        q=Qna.objects.get(id=qid)
        q.answer=answer
        q.review=user
        q.save()
        msg="Answered"

    return render(request,"manager/mrequest.html",{'msg':msg,"data":data})

def admincust(request):
    users=Customer.objects.all()
    review=Reviewer.objects.all()

    return render(request,'admin/admincust.html',{'users':users,'review':review})


def toggleactive(request):
    uid=request.GET['uid']
    user=User.objects.get(id=uid)
    user.is_active=not (user.is_active)
    user.save()
    return redirect('/admincust')

def usertechnews(request):
    if request.POST:
        search = request.POST['search']
        response = rs.get(f'https://newsapi.org/v2/everything?q={search}&apiKey=d8d7834030fb4b2f949807cced7919cc')
    else:
        response = rs.get('https://newsapi.org/v2/everything?q=Tech&apiKey=d8d7834030fb4b2f949807cced7919cc')
    if response.status_code == 200:
        data = response.json()  
        data = data['articles'] 
    else:
        print('Failed to fetch data:', response.status_code)
    return render(request, "customer/usertechnews.html",{"data":data})