from rest_framework import generics, permissions
from .models import VendorProfile
from .serializers import VendorProfileSerializer

class VendorProfileCreateView(generics.CreateAPIView):
    serializer_class=VendorProfileSerializer
    permission_classes=[permissions.IsAuthenticated]
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)