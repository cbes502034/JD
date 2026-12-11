"""
URL configuration for app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
# include：把某個 app 自己的網址表整個接進來（例如 center/urls.py）
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    # 空字串 '' 代表首頁 /；開頭是首頁的網址，接下來交給 center/urls.py 決定對到哪個 view
    path('', include('center.urls')),
    path('product/', include('product.urls'))
]
