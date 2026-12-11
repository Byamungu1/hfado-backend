from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import (
    User, ProduceItem, Project, ProduceOrder,
    ContactInquiry, AboutUs, Department, TeamMember, ContactUs
)

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # 1. Dynamically swap 'username' field configuration for 'email'
        # This prevents DRF from throwing a "This field is required" error for username.
        
    
    def validate(self, attrs):
        # 2. Map 'email' to 'username' behind the scenes because 
        # SimpleJWT's internal authentication relies on the 'username' key in attrs
        attrs['username'] = attrs.get('username')
        
        # 3. Call the parent validation which performs the actual authentication check
        data = super().validate(attrs)
        
        # Optional: You can also return custom data alongside the tokens to the frontend directly
        data['user'] = {
            'email': self.user.email,
            'first_name': self.user.first_name,
            'last_name': self.user.last_name
        }
        return data

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'first_name', 'last_name']
        read_only_fields = ['id']


class ProduceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProduceItem
        fields = [
            'id', 'name', 'category', 'unit', 'price',
            'stock_status', 'description', 'image', 'updated_at'
        ]
        read_only_fields = ['id', 'updated_at']


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            'id', 'title', 'slug', 'status', 'department',
            'summary', 'objective', 'funding_needed_kes',
            'funding_progress_notes', 'cover_image', 'percentage_funded',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class ProduceOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProduceOrder
        fields = [
            'id', 'produce_item_id', 'buyer_name', 'buyer_email',
            'buyer_phone', 'quantity', 'delivery_notes',
            'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class ContactInquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactInquiry
        fields = [
            'id', 'sender_name', 'sender_contact', 'organization',
            'inquiry_type', 'project_id', 'message', 'is_resolved', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class AboutUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutUs
        fields = [
            'id', 'history', 'slug', 'mission', 'vision',
            'coreValues', 'revenueSources', 'reinvestmentAreas',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = [
            'id', 'name', 'slug', 'description',
            'keyActivities', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamMember
        fields = [
            'id', 'name', 'slug', 'role', 'department_id',
            'bio', 'profile_image_url', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class ContactUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactUs
        fields = [
            'id', 'address', 'phone_number', 'email',
            'facebook_url', 'instagram_url', 'linkedin_url'
        ]
        read_only_fields = ['id']
