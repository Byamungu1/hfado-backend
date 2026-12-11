from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import URLValidator

# Create your models here.


class User(AbstractUser):
    USER_ROLE = ((
    'admin', 'Admin'),
    ('staff', 'Staff')
    )

    email = models.EmailField(unique=True)
    role = models.CharField(choices=USER_ROLE, default='staff', max_length=20)
    
class ProduceItem(models.Model):
    CATEGORY_CHOICES = ((
    'vegetable', 'Vegetable'),
    ('fish_fingerlings', 'Fish Fingerlings'),
    ('chicken', 'Chicken'),
    ('eggs', 'Eggs'),
    ('goats', 'Goats'),
    )
    
    UNIT_CHOICES = ((
        ('kg', 'Kilogram'),
        ('g', 'Gram'),
        ('tray', 'Tray'),
    ))
    
    STOCK_STATUS_CHOICES = (
        ('in_stock', 'In Stock'),
        ('harvest_soon', 'Harvest Soon'),
        ('out_of_stock', 'Out of Stock'),)
    
    name=models.CharField(max_length=25)
    category=models.CharField(max_length=25, choices=CATEGORY_CHOICES, default='vegetable')
    unit=models.CharField(choices=UNIT_CHOICES, default='kg', max_length=20)
    price=models.DecimalField(max_digits=10, decimal_places=2)
    stock_status=models.CharField(choices=STOCK_STATUS_CHOICES, default='in_stock', max_length=20)
    description=models.TextField(default='', max_length=100)
    image=models.ImageField(upload_to='produce_images/', blank=True, null=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-updated_at']
        
class Project(models.Model):
    ORDER_STATUS_CHOICES = ((
    'awaiting_funding', 'Awaiting Funding'),
     ('running', 'Running'),
     ('completed', 'Completed'),                       
                            )
    title=models.CharField(max_length=40)
    slug=models.SlugField(max_length=25, unique=True)
    status=models.CharField(choices=(ORDER_STATUS_CHOICES), default='Awaiting_funding', max_length=25)
    department=models.CharField(max_length=25)
    summary=models.TextField(default='', max_length=200)
    objective=models.TextField(default='', max_length=100)
    funding_needed_kes=models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    funding_progress_notes=models.TextField(default='', max_length=100)
    cover_image=models.ImageField(upload_to='project_images/', blank=True, null=True)
    percentage_funded=models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

class ProduceOrder(models.Model):
    ORDER_STATUS_CHOICES = ((
    'new', 'New'),
    ('confirmed', 'Confirmed'),                       
    ('delivered', 'Delivered'),
    ('cancelled', 'Cancelled')
    )
    
    produce_item_id=models.ForeignKey(ProduceItem, on_delete=models.CASCADE, related_name='produce_orders')
    buyer_name=models.CharField(max_length=25)
    buyer_email=models.EmailField()
    buyer_phone=models.CharField(max_length=15)
    quantity=models.DecimalField(max_digits=10, decimal_places=2)
    delivery_notes=models.TextField(default='', max_length=100)
    status=models.CharField(choices=(ORDER_STATUS_CHOICES), default='new', max_length=25)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
class ContactInquiry(models.Model):
    INQUIRY_TYPE_CHOICES = ((
    'Partnership', 'Partnership'),
    ('bulk_order', 'Bulk Order'),
    ('general_inquiry', 'General Inquiry'),
    ('training_request', 'Training Request'),
)
    
    sender_name=models.CharField(max_length=25)
    sender_contact=models.CharField(max_length=15)
    organization=models.CharField(max_length=25, null=True, blank=True)
    inquiry_type=models.CharField(max_length=25, choices=(INQUIRY_TYPE_CHOICES), default='Partnership')
    project_id=models.ForeignKey(Project, on_delete=models.CASCADE, related_name='contact_inquiries', null=True, blank=True)
    message=models.TextField(default='', max_length=100)
    is_resolved=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    
class AboutUs(models.Model):
    history=models.CharField(max_length=40)
    slug=models.SlugField(max_length=25, unique=True)
    mission=models.TextField(default='', max_length=200)
    vision=models.TextField(default='', max_length=100)
    coreValues=models.JSONField(default=list, blank=True)
    revenueSources=models.JSONField(default=list, blank=True)
    reinvestmentAreas=models.JSONField(default=list, blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


class Department(models.Model):
    name=models.CharField(max_length=25)
    slug=models.SlugField(max_length=25, unique=True)
    description=models.TextField(default='', max_length=200)
    keyActivities=models.JSONField(default=list, blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    

class TeamMember(models.Model):
    name=models.CharField(max_length=25)
    slug=models.SlugField(max_length=25, unique=True)
    role=models.CharField(max_length=25)
    department_id=models.ForeignKey(Department, on_delete=models.CASCADE, related_name='team_members')
    bio=models.TextField(default='', max_length=200)
    profile_image_url=models.URLField(default='', max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
class ContactUs(models.Model):
    address=models.CharField(max_length=100)
    phone_number=models.CharField(max_length=15)
    email=models.EmailField()
    facebook_url=models.URLField(default='', max_length=100)
    instagram_url=models.URLField(default='', max_length=100)
    linkedin_url=models.URLField(default='', max_length=100)
    
    
