from rest_framework import serializers
from app.models import User
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','email','password']

    def create(self,validatedata):
        u = User.objects.create_user(**validatedata)
        u.save()
        return u

