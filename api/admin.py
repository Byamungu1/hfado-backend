from django.contrib import admin
from .models import AboutUs, ContactUs, TeamMember, User, ProduceItem, Project, ProduceOrder, ContactInquiry

# Register your models here.

admin.site.site_header = "HFADO Admin"
admin.site.site_title = "HFADO Admin Portal"

admin.site.index_title = "Welcome to HFADO Admin Portal"

admin.site.register(User)
admin.site.register(ProduceItem)
admin.site.register(Project)
admin.site.register(ProduceOrder)
admin.site.register(ContactInquiry)
admin.site.register(AboutUs)
admin.site.register(TeamMember)
admin.site.register(ContactUs)