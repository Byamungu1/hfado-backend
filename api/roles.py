from rolepermissions.roles import AbstractUserRole

class Admin(AbstractUserRole):
    available_permissions = {
        'manage_users': True,
        'manage_produce': True,
        'manage_projects': True,
        'manage_orders': True,
        'manage_inquiries': True,
        'manage_content': True,
        'view_analytics': True,
    }

class Staff(AbstractUserRole):
    available_permissions = {
        'manage_produce': True,
        'manage_projects': True,
        'manage_orders': True,
        'manage_inquiries': True,
        'view_analytics': False,
    }