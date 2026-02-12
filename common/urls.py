from django.urls import path
from django.contrib.auth import views as auth_views
from . import views  # <-- 이 줄이 반드시 있어야 'views'를 사용할 수 있습니다!

app_name = 'common'

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='common/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/', views.signup, name='signup'),
]    
