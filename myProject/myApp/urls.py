from django.contrib import admin
from django.urls import path
from myApp.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',productPage, name='pro'),
    path('addproduct/',addproductPage, name='addpro'),
    path('editproduct/<int:id>/',editproductPage, name='editpro'),
    path('deleteproduct/<int:id>/',deleteproductPage, name='deletepro'),


    path('review/',reviewPage, name='review'),
    path('addreview/',addreviewPage, name='addreview'),
    path('editreview/<int:id>/',editreviewPage, name='editreview'),
    path('deletereview/<int:id>/',deletereviewPage, name='deletereview'),
   
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
