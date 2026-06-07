from django.urls import path
from . import views
app_name = 'blog'

urlpatterns = [
    path("", views.post_list, name='post_list'),
    path("<int:day>/<int:month>/<int:year>/<slug:post>",
         views.post_detail,
         name='post_detail')
]

#Обработка ошибок
handler404 ='blog.views.error_404'
handler500 ='blog.views.error_500'
