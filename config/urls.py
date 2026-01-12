from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


def home_redirect(request):
    return redirect('dashboard')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_redirect),
    path('', include('apps.reports.urls')),

    # 🔐 JWT AUTH URLs (THIS WAS MISSING / WRONG)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # 📦 API MODULES
    path('api/', include('apps.projects.api_urls')),
]
