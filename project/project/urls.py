
from django.contrib import admin
from django.urls import path, include
#from approject import views

# urlpatterns = [
#     path('', views.func),
#     path('about/', views.about),
#     path('contact/', views.contact),
#     path('details/', views.details),
#
# ]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('approject.urls')),

]
# from django.contrib import admin
# from django.urls import path
# from django.conf import settings
# from django.conf.urls.static import static
# #from approject.views import index
# from approject.views import index
# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', index, name='index'),
# ]
#
# # Для отображения медиа-файлов в разработке
# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
