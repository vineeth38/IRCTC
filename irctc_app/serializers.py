from rest_framework import serializers
from .models import Users,Trains
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=Users
        fields="__all__"
class TrainsSerializer(serializers.ModelSerializer):
    class Meta:
        model=Trains
        fields="__all__"