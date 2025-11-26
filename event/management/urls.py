from django.urls import path
from.import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('',views.index,name='index'),
    path('about/',views.about,name='about'),
    path('events/',views.events,name='events'),
    path('booking/',views.booking,name='booking'),
    path('contact/',views.contact,name='contact'),
    path('gallery/', views.gallery, name='gallery'),
    
    
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)