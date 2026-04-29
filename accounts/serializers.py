from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model

User = get_user_model()
from .services import AuthService

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            'username', 'email', 'password',
            'role', 'phone_number',
            'first_name', 'last_name'
        ]

    def validate_password(self, value):
        validate_password(value)
        return value

    def validate_phone_number(self, value):
        value = value.strip()

        if not value.isdigit():
            raise serializers.ValidationError("Phone number must contain only digits.")

        if len(value) != 10:
            raise serializers.ValidationError("Must be exactly 10 digits.")

        if not (value.startswith("97") or value.startswith("98")):
            raise serializers.ValidationError("Must start with 97 or 98.")

        return value

    def create(self, validated_data):
        request = self.context.get("request")
        return AuthService.create_user(validated_data, request)
    
class ForgotPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def save(self):
        email = self.validated_data['email']

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return  # don't leak user existence

        AuthService.send_reset_password_email(user)

class ResetPasswordSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate_password(self, value):
        validate_password(value)
        return value

    def save(self):
        user_id = force_str(urlsafe_base64_decode(self.validated_data['uid']))
        user = User.objects.get(pk=user_id)

        if not default_token_generator.check_token(user, self.validated_data['token']):
            raise serializers.ValidationError("Invalid or expired token")

        user.set_password(self.validated_data['password'])
        user.save()
        return user
    
class EmailLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        from django.contrib.auth import get_user_model
        from rest_framework_simplejwt.tokens import RefreshToken

        User = get_user_model()

        email = data['email'].strip().lower()
        password = data['password']

        user = User.objects.filter(email=email).first()

        if not user:
            raise serializers.ValidationError("Invalid credentials")

        if not user.check_password(password):
            raise serializers.ValidationError("Invalid credentials")

        if not user.is_active:
            raise serializers.ValidationError("Account not verified")

        refresh = RefreshToken.for_user(user)

        return {
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role,
                'phone_number': user.phone_number,
            },
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }
        
class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()