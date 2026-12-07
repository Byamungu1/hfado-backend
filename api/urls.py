from django.urls import path
from .views import (
    UserListCreateView, UserDetailView,
    ProduceItemListCreateView, ProduceItemDetailView,
    ProjectListCreateView, ProjectDetailView,
    ProduceOrderListCreateView, ProduceOrderDetailView,
    ContactInquiryListCreateView, ContactInquiryDetailView,
    AboutUsListCreateView, AboutUsDetailView,
    DepartmentListCreateView, DepartmentDetailView,
    TeamMemberListCreateView, TeamMemberDetailView,
    ContactUsListCreateView, ContactUsDetailView
)

urlpatterns = [
    # User endpoints
    path('users/', UserListCreateView.as_view(), name='user-list-create'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user-detail'),

    # ProduceItem endpoints
    path('produce-items/', ProduceItemListCreateView.as_view(), name='produce-item-list-create'),
    path('produce-items/<int:pk>/', ProduceItemDetailView.as_view(), name='produce-item-detail'),

    # Project endpoints
    path('projects/', ProjectListCreateView.as_view(), name='project-list-create'),
    path('projects/<int:pk>/', ProjectDetailView.as_view(), name='project-detail'),

    # ProduceOrder endpoints
    path('produce-orders/', ProduceOrderListCreateView.as_view(), name='produce-order-list-create'),
    path('produce-orders/<int:pk>/', ProduceOrderDetailView.as_view(), name='produce-order-detail'),

    # ContactInquiry endpoints
    path('contact-inquiries/', ContactInquiryListCreateView.as_view(), name='contact-inquiry-list-create'),
    path('contact-inquiries/<int:pk>/', ContactInquiryDetailView.as_view(), name='contact-inquiry-detail'),

    # AboutUs endpoints
    path('about-us/', AboutUsListCreateView.as_view(), name='about-us-list-create'),
    path('about-us/<int:pk>/', AboutUsDetailView.as_view(), name='about-us-detail'),

    # Department endpoints
    path('departments/', DepartmentListCreateView.as_view(), name='department-list-create'),
    path('departments/<int:pk>/', DepartmentDetailView.as_view(), name='department-detail'),

    # TeamMember endpoints
    path('team-members/', TeamMemberListCreateView.as_view(), name='team-member-list-create'),
    path('team-members/<int:pk>/', TeamMemberDetailView.as_view(), name='team-member-detail'),

    # ContactUs endpoints
    path('contact-us/', ContactUsListCreateView.as_view(), name='contact-us-list-create'),
    path('contact-us/<int:pk>/', ContactUsDetailView.as_view(), name='contact-us-detail'),
]