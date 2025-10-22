from django.contrib.auth import get_user_model
from djoser.serializers import UserSerializer as BaseUserSerializer

from rest_framework import serializers



User = get_user_model()

class CurrentUserSerializer(BaseUserSerializer):
    class Meta(BaseUserSerializer.Meta):
        fields = ("id", "email", "first_name", "last_name", "national_code", "phone_number")



# Profile Serializers
class UserProfilePrivateSerializer(serializers.ModelSerializer):
    class Meta:
        model = get_user_model()
        fields = ('first_name', 'last_name', 'phone_number', 'national_code')
        extra_kwargs = {
            'national_code': {'validators': []},
            'phone_number': {'validators': []},
        }

class UserProfilePublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = get_user_model()
        fields = ('first_name', 'last_name')
