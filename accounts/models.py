from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    CUSTOMER='customer';
    VENDOR='vendor';
    ADMIN='admin';
    ROLE_CHOICES=[(CUSTOMER,'Customer'),(VENDOR,'Vendor'),(ADMIN,'Admin')]
    role=models.CharField(max_length=20,choices=ROLE_CHOICES,default=CUSTOMER)
    phone_number= models.CharField(max_length=20,blank=True,null=True)
    is_active=models.BooleanField(default=False)


class EmailVerificationToken(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='email_verification_token')
    verification_token = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"Email Verification Token for {self.user.email}" 