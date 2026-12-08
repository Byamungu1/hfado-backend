from rest_framework import generics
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
    
    permission_classes = []
    authentication_classes = []
    


class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
    permission_classes = []
    authentication_classes = []
    


class ProduceItemListCreateView(generics.ListCreateAPIView):
    queryset = ProduceItem.objects.all()
    serializer_class = ProduceItemSerializer
    
    permission_classes = []
    authentication_classes = []
    


class ProduceItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProduceItem.objects.all()
    serializer_class = ProduceItemSerializer
    
    permission_classes = []
    authentication_classes = []
    

class ProjectListCreateView(generics.ListCreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    
    permission_classes = []
    authentication_classes = []
    


class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    
    permission_classes = []
    authentication_classes = []
    


class ProduceOrderListCreateView(generics.ListCreateAPIView):
    queryset = ProduceOrder.objects.all()
    serializer_class = ProduceOrderSerializer
    
    permission_classes = []
    authentication_classes = []


class ProduceOrderDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProduceOrder.objects.all()
    serializer_class = ProduceOrderSerializer
    
    permission_classes = []
    authentication_classes = []
    


class ContactInquiryListCreateView(generics.ListCreateAPIView):
    queryset = ContactInquiry.objects.all()
    serializer_class = ContactInquirySerializer
    
    permission_classes = []
    authentication_classes = []


class ContactInquiryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ContactInquiry.objects.all()
    serializer_class = ContactInquirySerializer
    
    permission_classes = []
    authentication_classes = []


class AboutUsListCreateView(generics.ListCreateAPIView):
    queryset = AboutUs.objects.all()
    serializer_class = AboutUsSerializer
    
    permission_classes = []
    authentication_classes = []

class AboutUsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = AboutUs.objects.all()
    serializer_class = AboutUsSerializer
    
    permission_classes = []
    authentication_classes = []


class DepartmentListCreateView(generics.ListCreateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    
    authentication_classes = []
    permission_classes = []


class DepartmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class TeamMemberListCreateView(generics.ListCreateAPIView):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    

class TeamMemberDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    


class ContactUsListCreateView(generics.ListCreateAPIView):
    queryset = ContactUs.objects.all()
    serializer_class = ContactUsSerializer
    


class ContactUsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ContactUs.objects.all()
    serializer_class = ContactUsSerializer
    
