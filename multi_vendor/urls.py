from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from accounts.views import (
    RegisterView,
    EmailLoginView,
    VerifyEmailView,   # ✅ ADD THIS
    LogoutView         # (if you created logout API)
)

from vendors.views import VendorProfileCreateView
from products.views import ProductViewSet, CategoryViewSet


router = DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'categories', CategoryViewSet)


urlpatterns = [
    path('admin/', admin.site.urls),

    # ================= AUTH =================
    path('api/register/', RegisterView.as_view(), name='register'),
    path('api/login/', EmailLoginView.as_view(), name='login'),
    # path('api/email_login/', EmailLoginView.as_view(), name='email-login'),

    # JWT
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),

    # EMAIL VERIFICATION (IMPORTANT FIX)
    path(
        'api/verify-email/<uidb64>/<token>/',
        VerifyEmailView.as_view(),
        name='verify-email'
    ),

    # LOGOUT (if using blacklist)
    path('api/logout/', LogoutView.as_view(), name='logout'),

    # ================= VENDOR =================
    path('api/vendor/create/', VendorProfileCreateView.as_view(), name='vendor-create'),

    # ================= PRODUCTS =================
    path('api/', include(router.urls)),
]