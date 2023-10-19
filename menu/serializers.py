from rest_framework import serializers
from .models import MenuItem , Category , Order , critics_and_suggestions
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class MenuItemSerializer(serializers.ModelSerializer):
  
    image = serializers.ImageField(max_length=None, use_url=True)
    class Meta:
        model = MenuItem
        fields = ('id', 'name', 'description', 'price', 'image', 'is_available', 'category', 'day_food')


class CategorySerializer(serializers.ModelSerializer):
    menu_items = MenuItemSerializer(many=True , read_only=True) 
    image = serializers.ImageField(max_length=None, use_url=True)
    class Meta:
        model = Category
        fields = '__all__'


class Critics_Suggestions_serializers(serializers.ModelSerializer):
    class Meta:
        model = critics_and_suggestions
        fields = '__all__'


class OrderSerializer_SuperUser(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ['table', 'amount' , 'status' , 'created_at']