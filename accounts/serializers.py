from rest_framework import serializers
from .models import Account  # Apni model ka naam yahan dalein

class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = '__all__'
