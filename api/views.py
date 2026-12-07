from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import (
    User, ProduceItem, Project, ProduceOrder,
    ContactInquiry, AboutUs, Department, TeamMember, ContactUs
)
from .serializers import (
    UserSerializer, ProduceItemSerializer, ProjectSerializer,
    ProduceOrderSerializer, ContactInquirySerializer, AboutUsSerializer,
    DepartmentSerializer, TeamMemberSerializer, ContactUsSerializer
)


class UserListCreateView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProduceItemListCreateView(generics.ListCreateAPIView):
    queryset = ProduceItem.objects.all()
    serializer_class = ProduceItemSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProduceItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProduceItem.objects.all()
    serializer_class = ProduceItemSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class ProjectListCreateView(generics.ListCreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProduceOrderListCreateView(generics.ListCreateAPIView):
    queryset = ProduceOrder.objects.all()
    serializer_class = ProduceOrderSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProduceOrderDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProduceOrder.objects.all()
    serializer_class = ProduceOrderSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ContactInquiryListCreateView(generics.ListCreateAPIView):
    queryset = ContactInquiry.objects.all()
    serializer_class = ContactInquirySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ContactInquiryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ContactInquiry.objects.all()
    serializer_class = ContactInquirySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class AboutUsListCreateView(generics.ListCreateAPIView):
    queryset = AboutUs.objects.all()
    serializer_class = AboutUsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class AboutUsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = AboutUs.objects.all()
    serializer_class = AboutUsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class DepartmentListCreateView(generics.ListCreateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class DepartmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class TeamMemberListCreateView(generics.ListCreateAPIView):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class TeamMemberDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ContactUsListCreateView(generics.ListCreateAPIView):
    queryset = ContactUs.objects.all()
    serializer_class = ContactUsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ContactUsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ContactUs.objects.all()
    serializer_class = ContactUsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
