from rest_framework import serializers
from .models import category
from tovarlar.models import products
from tovarlar.models import ProductImage

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image']

class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    class Meta:
        model = products
        fields = ['id', 'name', 'price', 'description', 'images']

class SubCategorySerializer(serializers.ModelSerializer):
    products = ProductSerializer(many=True, read_only=True)
    class Meta:
        model = category
        fields = ['id', 'category_name', 'products']

class CategorySerializer(serializers.ModelSerializer):
    subcategory = SubCategorySerializer(many=True, read_only=True)

    class Meta:
        model = category
        fields = ['id', 'category_name', 'subcategory']

