from django.contrib.auth.forms import UserCreationForm as BaseUserCreationForm, UserChangeForm as BaseUserChangeForm

from apps.core.models import User


class UserCreationForm(BaseUserCreationForm):
    class Meta:
        model = User
        fields = ("email", "password1", "password2")


class UserChangeForm(BaseUserChangeForm):
    class Meta:
        model = User
        fields = ("email", "phone_number", "national_code")
