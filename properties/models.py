from django.db import models
from django.conf import settings


class PropertyManager(models.Manager):

    def for_sale(self):
        return self.filter(status='sale')

    def for_rent(self):
        return self.filter(status='rent')

    def in_city(self, city):
        return self.filter(city__icontains=city)

    def by_owner(self, user):
        return self.filter(owner=user)

    def with_filters(self, filters):
        queryset = self.all()

        if filters.get('city'):
            queryset = queryset.filter(
                city__icontains=filters['city']
            )

        if filters.get('status'):
            queryset = queryset.filter(
                status=filters['status']
            )

        if filters.get('min_price'):
            queryset = queryset.filter(
                price__gte=filters['min_price']
            )

        if filters.get('max_price'):
            queryset = queryset.filter(
                price__lte=filters['max_price']
            )

        if filters.get('min_area'):
            queryset = queryset.filter(
                area__gte=filters['min_area']
            )

        if filters.get('max_area'):
            queryset = queryset.filter(
                area__lte=filters['max_area']
            )

        if filters.get('rooms'):
            queryset = queryset.filter(
                rooms=filters['rooms']
            )

        return queryset


class Property(models.Model):
    objects = PropertyManager()

    PROPERTY_TYPES = (
        ('apartment', 'Apartment'),
        ('villa', 'Villa'),
        ('land', 'Land'),
        ('commercial', 'Commercial'),
    )

    STATUS_CHOICES = (
        ('sale', 'For Sale'),
        ('rent', 'For Rent'),
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    property_type = models.CharField(
        max_length=20,
        choices=PROPERTY_TYPES
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )

    price = models.PositiveBigIntegerField()
    area = models.PositiveIntegerField()
    rooms = models.PositiveSmallIntegerField()

    address = models.CharField(max_length=300)
    city = models.CharField(max_length=100)

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='properties'
    )

    amenities = models.ManyToManyField(
    'Amenity',
    blank=True,
    related_name='properties'
)

created_at = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return self.title

class Amenity(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class PropertyImage(models.Model):
    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(upload_to='properties/')

    def __str__(self):
        return f"Image for {self.property.title}"