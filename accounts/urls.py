from django.urls import path

from . import views

from django.contrib.auth import views as auth_views

from django.urls import reverse_lazy
from . import views

app_name = 'accounts'

urlpatterns = [
    #1つ目が signup にマッチしたパターン
    #ユーザーを登録するページ
    path('signup/',
         views.SignUpView.as_view(),
         name='signup'),
    #2つ目が signup_success にマッチしたパターン
    #ユーザーの登録が完了したページ
    path('signup_success/',
         views.SignUpSuccessView.as_view(),
         name='signup_success'),
    path('login/',
         auth_views.LoginView.as_view(template_name='login.html'),
         name='login'
         ),
    path("logout/",
    auth_views.LogoutView.as_view(next_page=reverse_lazy("start")), 
    name="logout",

         ),
    

    path("start/", views.start_view, name="start"),
    path('contact/', views.contact_view, name='contact'),

    
]

  

