from rest_framework import serializers
from users.models import CustomUser
from django.contrib.auth.password_validation import validate_password

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    confirm_password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = CustomUser
        fields = ['email', 'username', 'password', 'confirm_password', 'role']
        extra_kwargs = {
            'email': {'required': True},
            'username': {'required': True},
            'role': {'required': False}
        }
    def create(self, validated_data):
        user = CustomUser.objects.create(
            username = validated_data['username'],
            email = validated_data['email'],
            role =  validated_data.get('role', 'student')  # Default to 'student' if not provided
        )
        user.set_password(validated_data['password'])
        user.save()
        return user
