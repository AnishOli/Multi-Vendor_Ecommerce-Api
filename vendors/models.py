from django.db import models
from django.conf import settings

class VendorProfile(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='vendor_profile')
    store_name=models.CharField(max_length=150)
    logo=models.ImageField(upload_to='stores/',blank=True,null=True)
    description=models.TextField(blank=True)
    verified=models.BooleanField(default=False)

    def __str__(self):
        return self.store_name