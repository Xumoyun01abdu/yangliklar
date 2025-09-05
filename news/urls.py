from django.urls import path

from .views import home, news_by_category, news_detail, save_comments

urlpatterns = [
    path('', home, name="home"),
    path('category/<int:category_id>/', news_by_category, name='by_category'),
    path('news/<int:pk>/', news_detail, name='news_detail'),
    path('save_comments/<int:pk>/', save_comments, name='save_comments'),

]
