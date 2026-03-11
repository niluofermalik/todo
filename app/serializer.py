from rest_framework import serializers
from .models import Product
from .models import Student


class productSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product 
        fields = '__all__'


class studentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
