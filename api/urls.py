from django.urls import path
from .views import (
    UserListView, UserCreateView, UserDetailView, UserUpdateView, UserDeleteView,
    ProduceItemListView, ProduceItemCreateView, ProduceItemDetailView, ProduceItemUpdateView, ProduceItemDeleteView,
    ProjectListView, ProjectCreateView, ProjectDetailView, ProjectUpdateView, ProjectDeleteView,
    ProduceOrderListView, ProduceOrderCreateView, ProduceOrderDetailView, ProduceOrderUpdateView, ProduceOrderDeleteView,
    ContactInquiryListView, ContactInquiryCreateView, ContactInquiryDetailView, ContactInquiryUpdateView, ContactInquiryDeleteView,
    AboutUsListView, AboutUsCreateView, AboutUsDetailView, AboutUsUpdateView, AboutUsDeleteView,
    DepartmentListView, DepartmentCreateView, DepartmentDetailView, DepartmentUpdateView, DepartmentDeleteView,
    TeamMemberListView, TeamMemberCreateView, TeamMemberDetailView, TeamMemberUpdateView, TeamMemberDeleteView,
    ContactUsListView, ContactUsCreateView, ContactUsDetailView, ContactUsUpdateView, ContactUsDeleteView, CustomTokenObtainPairView,
    CurrentUserView
)

urlpatterns = [
    # User endpoints
    path('auth/login/', CustomTokenObtainPairView.as_view(), name='user-login'),
    path('users/', UserListView.as_view(), name='user-list'),
    path('users/create/', UserCreateView.as_view(), name='user-create'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user-detail'),
    path('users/<int:pk>/update/', UserUpdateView.as_view(), name='user-update'),
    path('users/<int:pk>/delete/', UserDeleteView.as_view(), name='user-delete'),
    
    path('user/me/', CurrentUserView.as_view(), name='current-user'),

    # ProduceItem endpoints
    path('produce-items/', ProduceItemListView.as_view(), name='produce-item-list'),
    path('produce-items/create/', ProduceItemCreateView.as_view(), name='produce-item-create'),
    path('produce-items/<int:pk>/', ProduceItemDetailView.as_view(), name='produce-item-detail'),
    path('produce-items/<int:pk>/update/', ProduceItemUpdateView.as_view(), name='produce-item-update'),
    path('produce-items/<int:pk>/delete/', ProduceItemDeleteView.as_view(), name='produce-item-delete'),

    # Project endpoints
    path('projects/', ProjectListView.as_view(), name='project-list'),
    path('projects/create/', ProjectCreateView.as_view(), name='project-create'),
    path('projects/<int:pk>/', ProjectDetailView.as_view(), name='project-detail'),
    path('projects/<int:pk>/update/', ProjectUpdateView.as_view(), name='project-update'),
    path('projects/<int:pk>/delete/', ProjectDeleteView.as_view(), name='project-delete'),

    # ProduceOrder endpoints
    path('produce-orders/', ProduceOrderListView.as_view(), name='produce-order-list'),
    path('produce-orders/create/', ProduceOrderCreateView.as_view(), name='produce-order-create'),
    path('produce-orders/<int:pk>/', ProduceOrderDetailView.as_view(), name='produce-order-detail'),
    path('produce-orders/<int:pk>/update/', ProduceOrderUpdateView.as_view(), name='produce-order-update'),
    path('produce-orders/<int:pk>/delete/', ProduceOrderDeleteView.as_view(), name='produce-order-delete'),

    # ContactInquiry endpoints
    path('contact-inquiries/', ContactInquiryListView.as_view(), name='contact-inquiry-list'),
    path('contact-inquiries/create/', ContactInquiryCreateView.as_view(), name='contact-inquiry-create'),
    path('contact-inquiries/<int:pk>/', ContactInquiryDetailView.as_view(), name='contact-inquiry-detail'),
    path('contact-inquiries/<int:pk>/update/', ContactInquiryUpdateView.as_view(), name='contact-inquiry-update'),
    path('contact-inquiries/<int:pk>/delete/', ContactInquiryDeleteView.as_view(), name='contact-inquiry-delete'),

    # AboutUs endpoints
    path('about-us/', AboutUsListView.as_view(), name='about-us-list'),
    path('about-us/create/', AboutUsCreateView.as_view(), name='about-us-create'),
    path('about-us/<int:pk>/', AboutUsDetailView.as_view(), name='about-us-detail'),
    path('about-us/<int:pk>/update/', AboutUsUpdateView.as_view(), name='about-us-update'),
    path('about-us/<int:pk>/delete/', AboutUsDeleteView.as_view(), name='about-us-delete'),

    # Department endpoints
    path('departments/', DepartmentListView.as_view(), name='department-list'),
    path('departments/create/', DepartmentCreateView.as_view(), name='department-create'),
    path('departments/<int:pk>/', DepartmentDetailView.as_view(), name='department-detail'),
    path('departments/<int:pk>/update/', DepartmentUpdateView.as_view(), name='department-update'),
    path('departments/<int:pk>/delete/', DepartmentDeleteView.as_view(), name='department-delete'),

    # TeamMember endpoints
    path('team-members/', TeamMemberListView.as_view(), name='team-member-list'),
    path('team-members/create/', TeamMemberCreateView.as_view(), name='team-member-create'),
    path('team-members/<int:pk>/', TeamMemberDetailView.as_view(), name='team-member-detail'),
    path('team-members/<int:pk>/update/', TeamMemberUpdateView.as_view(), name='team-member-update'),
    path('team-members/<int:pk>/delete/', TeamMemberDeleteView.as_view(), name='team-member-delete'),

    # ContactUs endpoints
    path('contact-us/', ContactUsListView.as_view(), name='contact-us-list'),
    path('contact-us/create/', ContactUsCreateView.as_view(), name='contact-us-create'),
    path('contact-us/<int:pk>/', ContactUsDetailView.as_view(), name='contact-us-detail'),
    path('contact-us/<int:pk>/update/', ContactUsUpdateView.as_view(), name='contact-us-update'),
    path('contact-us/<int:pk>/delete/', ContactUsDeleteView.as_view(), name='contact-us-delete'),
]