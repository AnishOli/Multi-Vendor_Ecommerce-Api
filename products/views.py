from rest_framework import viewsets, permissions
from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer
from .permissions import IsVendorOwner

class CategoryViewSet(viewsets.ModelViewSet):
    queryset=Category.objects.all()
    serializer_class=CategorySerializer
    permission_classes=[permissions.IsAuthenticatedOrReadOnly]

class ProductViewSet(viewsets.ModelViewSet):
    queryset=Product.objects.all().order_by('-created_at')
    serializer_class=ProductSerializer

    def get_permissions(self):
        if self.action in ['update','partial_update','destroy']:
            return [permissions.IsAuthenticated(), IsVendorOwner()]
        if self.action == 'create':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]

    def perform_create(self, serializer):
        serializer.save(vendor=self.request.user.vendor_profile)