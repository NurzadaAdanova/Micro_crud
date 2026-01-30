from rest_framework import serializers
from .models import Category, SubCategory, Product, ProductImage, Review

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_image', 'category_name']


class SubCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id', 'sub_category_name', 'category']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'product']


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'user_id', 'product', 'text', 'stars', 'created_date']
        read_only_fields = ['user_id']


class ProductListSerializer(serializers.ModelSerializer):
    avg_rating = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'product_name', 'price', 'avg_rating']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()


class ProductDetailSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()
    reviews_count = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id', 'subcategory', 'product_name', 'price', 'article_number',
            'description', 'video', 'product_type', 'created_date',
            'images', 'reviews', 'avg_rating', 'reviews_count'
        ]

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_reviews_count(self, obj):
        return obj.get_count_people()
