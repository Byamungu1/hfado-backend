"""
Script to create demo users for HFADO staff portal.
Run this script from the hfado-backend directory.
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from api.models import User

def create_demo_users():
    """Create demo admin and staff users"""

    # Check if users already exist
    if User.objects.filter(username='admin').exists():
        print("Admin user already exists. Skipping creation.")
    else:
        admin_user = User.objects.create_user(
            username='admin',
            email='admin@hfado.org',
            password='admin123',
            first_name='HFADO',
            last_name='Admin',
            role='admin'
        )
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.save()
        print("[OK] Admin user created: admin / admin123")

    if User.objects.filter(username='staff').exists():
        print("Staff user already exists. Skipping creation.")
    else:
        staff_user = User.objects.create_user(
            username='staff',
            email='staff@hfado.org',
            password='staff123',
            first_name='HFADO',
            last_name='Staff',
            role='staff'
        )
        staff_user.is_staff = True
        staff_user.save()
        print("[OK] Staff user created: staff / staff123")

    print("\n=== Demo Users Summary ===")
    print("Admin:  username='admin',  password='admin123'")
    print("Staff:  username='staff',  password='staff123'")
    print("\nAccess the staff portal at: /staff/login")

if __name__ == '__main__':
    create_demo_users()
