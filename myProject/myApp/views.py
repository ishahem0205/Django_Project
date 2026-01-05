from django.shortcuts import render,redirect
from myApp.models import *
# Create your views here.
# product
def productPage(request):
    v_data=Product.objects.all()
    dict={
        'products':v_data
    } 
    return render(request,'product/product.html', dict)


def addproductPage(request):
    if request.method=='POST':
        v_name=request.POST.get('firstname')
        v_description=request.POST.get('description')
        v_price=request.POST.get('price')
        v_Created_at=request.POST.get('created')
        v_img=request.FILES.get('img')
        adding=Product(
            name=v_name,
            description=v_description,
            price=v_price,
            created_at=v_Created_at,
            img=v_img
        )
        adding.save()
        return redirect('pro')
    return render(request,'product/addproduct.html')


def editproductPage(request,id):
    e_data=Product.objects.get(id=id)
    editing={
        'eproducts':e_data
    }
    if request.method=='POST':
        v_name=request.POST.get('firstname')
        v_description=request.POST.get('description')
        v_price=request.POST.get('price')
        v_Created_at=request.POST.get('created')
        v_img=request.FILES.get('img')

        if not v_img:
            v_img=e_data.img

        e_data=Product(
            id=id,
            name=v_name,
            description=v_description,
            price=v_price,
            created_at=v_Created_at,
            img=v_img
        )
        e_data.save()
        return redirect('pro')

    return render(request,'product/editproduct.html', editing)

def deleteproductPage(request,id):
    Product.objects.get(id=id).delete()
    return redirect('pro')


#Review

def reviewPage(request):
    review=Review.objects.all()
    dict={
        'reviews':review
    }
    return render(request,'review/review.html', dict)

def addreviewPage(request):
    if request.method=="POST":
        v_title=request.POST.get('title')
        v_content=request.POST.get('content')
        v_rating=request.POST.get('rating')
        v_created_at=request.POST.get('created')
        v_img=request.FILES.get('img')
        adding=Review(
            title=v_title,
            content=v_content,
            rating=v_rating,
            created_at=v_created_at,
            img=v_img,
        )
        adding.save()
        return redirect('review')
    return render(request,'review/addreview.html')
def editreviewPage(request, id):
    v_review=Review.objects.get(id=id)
    editing={
        'reviews':v_review
    }
    if request.method=="POST":
        v_title=request.POST.get('title')
        v_content=request.POST.get('content')
        v_rating=request.POST.get('rating')
        v_created_at=request.POST.get('created')
        v_img=request.FILES.get('img')
        if not v_img:
            v_img=v_review.img

        v_review=Review(
            id=id,
            title=v_title,
            content=v_content,
            rating=v_rating,
            created_at=v_created_at,
            img=v_img,
        )
        v_review.save()
        return redirect('review')
    return render(request,'review/editreview.html', editing)
def deletereviewPage(request, id):
    Review.objects.get(id=id).delete()
    return redirect('review')
