"""
URL configuration for Property_Management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path,include

from propertyapp import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('login', views.login, name='login'),
    path('custhome',views.customer_home),
    path('userregistration', views.userregistration, name='userregistration'),
    path('managerregistration', views.managerregistration, name='managerregistration'),
    path('manghome', views.manager_home, name='index'),
    path('adminhome', views.admin_home, name='index'),
    path('addproperty', views.add_property, name='addproperty'),
    path('adminimages', views.adminimages, name='adminimages'),
    path('pdelete', views.pdelete, name='pdelete'),
    path('pdeleteimg', views.pdeleteimg, name='pdeleteimg'),
    path('cusdetails', views.cusdetails, name='cusdetails'),
    path('cart', views.cart, name='cart'),
    path('cartremove', views.cartremove, name='cartremove'),
    path('compare', views.compare, name='compare'),
    path('mangproducts', views.mangproducts, name='mangproducts'),
    path('mangreview', views.mangreview, name='mangreview'),
    path('reviewmedia', views.reviewmedia, name='reviewmedia'),
    path('productreviews', views.productreviews, name='productreviews'),
    path('technews', views.technews, name='technews'),
    path('usertechnews', views.usertechnews, name='usertechnews'),
    path('purchase', views.purchase, name='purchase'),
    path('userreport', views.userreport, name='userreport'),
    path('adminreport', views.adminreport, name='adminreport'),
    path('send', views.send, name='send'),
    path('usersend', views.usersend, name='usersend'),
    path('feedback', views.feedback, name='feedback'),
    path('feeddelete', views.feeddelete, name='feeddelete'),
    path('qna', views.qna, name='qna'),
    path('mrequest', views.mrequest, name='mrequest'),
    path('admincust',views.admincust,name='admincust'),
    path('toggleactive',views.toggleactive,name='toggleactive'),
]
