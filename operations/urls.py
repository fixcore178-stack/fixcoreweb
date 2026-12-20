from django.contrib import admin
from django.urls import path
admin.site.site_header='FixCore Operations'
admin.site.site_title='FixCore Operations'
urlpatterns=[path('',admin.site.urls)]
