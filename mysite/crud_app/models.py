from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Category(models.Model):
    category_image = models.ImageField(upload_to='category_images/', blank=True, null=True)
    category_name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    sub_category_name = models.CharField(max_length=50)

    def __str__(self):
        return self.sub_category_name


class Product(models.Model):
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='products')
    product_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    article_number = models.PositiveIntegerField(unique=True)
    description = models.TextField()
    video = models.FileField(upload_to='product_videos/', null=True, blank=True)
    product_type = models.CharField(max_length=20, choices=[('new', 'New'), ('used', 'Used')])
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name

    def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return round(sum(r.stars for r in reviews) / reviews.count(), 1)
        return 0

    def get_count_people(self):
        return self.reviews.count()


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='product_images/')

    def __str__(self):
        return f'{self.product.product_name}'


class Review(models.Model):
    user_id = models.PositiveIntegerField()
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    text = models.TextField()
    stars = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user_id', 'product')

    def __str__(self):
        return f'User {self.user_id} → {self.product}'
