from django.db import models

CATEGORY_CHOICES = [
    ('main_course', 'Main Course'),
    ('breads', 'Breads'),
    ('rice', 'Rice'),
    ('snacks', 'Snacks'),
    ('sweets', 'Sweets'),
    ('beverages', 'Beverages'),
]

class MenuItem(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    image_url = models.URLField(blank=True, default='')
    image = models.ImageField(upload_to='menu/', blank=True, null=True)
    is_veg = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url or 'https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=400'
