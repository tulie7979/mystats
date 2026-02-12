from django.contrib import admin
from django.urls import path, include
# 22번째 줄 근처의 잘못된 코드를 지우고 아래 한 줄로 바꿉니다.
from pybo.views import base_views



urlpatterns = [
    path('pybo/', include('pybo.urls')),
    path('common/', include('common.urls')),
    path('admin/', admin.site.urls),
    path('', base_views.index, name='index'),  # '/' 에 해당되는 path
]