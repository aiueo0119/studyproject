from django.urls import path
from . import views
app_name = 'study'


urlpatterns = [
    path('',views.IndexView.as_view(),name='index'),
    
    path('index/', views.index, name='index'),

    path('list/', views.study_list_view, name='study_list'),
    path('set_goal/', views.set_goal_view, name='set_goal'),

   

]



