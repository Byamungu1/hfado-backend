from rest_framework import generics, permissions
from rest_framework.permissions import IsAuthenticated

from rest_framework.response import Response

from rest_framework.views import APIView
from rest_framework import status

from rest_framework_simplejwt.views import TokenObtainPairView
from .models import (
    User, ProduceItem, Project, ProduceOrder,
    ContactInquiry, AboutUs, Department, TeamMember, ContactUs
)
from .serializers import (
    UserSerializer, ProduceItemSerializer, ProjectSerializer,
    ProduceOrderSerializer, ContactInquirySerializer, AboutUsSerializer,
    DepartmentSerializer, TeamMemberSerializer, ContactUsSerializer, CustomTokenObtainPairSerializer
)

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response({"success": True, "data": serializer.data}, status=status.HTTP_200_OK)

class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = []
    authentication_classes = []


class UserCreateView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]


class UserDetailView(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = []
    authentication_classes = []


class UserUpdateView(generics.UpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]


class UserDeleteView(generics.DestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]


class ProduceItemListView(generics.ListAPIView):
    queryset = ProduceItem.objects.all()
    serializer_class = ProduceItemSerializer
    permission_classes = []
    authentication_classes = []


class ProduceItemCreateView(generics.CreateAPIView):
    queryset = ProduceItem.objects.all()
    serializer_class = ProduceItemSerializer
    permission_classes = []
    authentication_classes = []


class ProduceItemDetailView(generics.RetrieveAPIView):
    queryset = ProduceItem.objects.all()
    serializer_class = ProduceItemSerializer
    permission_classes = []
    authentication_classes = []


class ProduceItemUpdateView(generics.UpdateAPIView):
    queryset = ProduceItem.objects.all()
    serializer_class = ProduceItemSerializer
    permission_classes = [IsAuthenticated]


class ProduceItemDeleteView(generics.DestroyAPIView):
    queryset = ProduceItem.objects.all()
    serializer_class = ProduceItemSerializer
    permission_classes = [IsAuthenticated]


class ProjectListView(generics.ListAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = []
    authentication_classes = []


class ProjectCreateView(generics.CreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    #permission_classes = [IsAuthenticated]


class ProjectDetailView(generics.RetrieveAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = []
    authentication_classes = []


class ProjectUpdateView(generics.UpdateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]


class ProjectDeleteView(generics.DestroyAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]


class ProduceOrderListView(generics.ListAPIView):
    queryset = ProduceOrder.objects.all()
    serializer_class = ProduceOrderSerializer
    permission_classes = []
    authentication_classes = []


class ProduceOrderCreateView(generics.CreateAPIView):
    queryset = ProduceOrder.objects.all()
    serializer_class = ProduceOrderSerializer
    permission_classes = []
    authentication_classes = []


class ProduceOrderDetailView(generics.RetrieveAPIView):
    queryset = ProduceOrder.objects.all()
    serializer_class = ProduceOrderSerializer
    permission_classes = []
    authentication_classes = []


class ProduceOrderUpdateView(generics.UpdateAPIView):
    queryset = ProduceOrder.objects.all()
    serializer_class = ProduceOrderSerializer
    permission_classes = [IsAuthenticated]


class ProduceOrderDeleteView(generics.DestroyAPIView):
    queryset = ProduceOrder.objects.all()
    serializer_class = ProduceOrderSerializer
    permission_classes = [IsAuthenticated]


class ContactInquiryListView(generics.ListAPIView):
    queryset = ContactInquiry.objects.all()
    serializer_class = ContactInquirySerializer
    permission_classes = []
    authentication_classes = []


class ContactInquiryCreateView(generics.CreateAPIView):
    queryset = ContactInquiry.objects.all()
    serializer_class = ContactInquirySerializer
    permission_classes = []
    authentication_classes = []



class ContactInquiryDetailView(generics.RetrieveAPIView):
    queryset = ContactInquiry.objects.all()
    serializer_class = ContactInquirySerializer
    permission_classes = []
    authentication_classes = []


class ContactInquiryUpdateView(generics.UpdateAPIView):
    queryset = ContactInquiry.objects.all()
    serializer_class = ContactInquirySerializer
    permission_classes = [IsAuthenticated]


class ContactInquiryDeleteView(generics.DestroyAPIView):
    queryset = ContactInquiry.objects.all()
    serializer_class = ContactInquirySerializer
    permission_classes = [IsAuthenticated]


class AboutUsListView(generics.ListAPIView):
    queryset = AboutUs.objects.all()
    serializer_class = AboutUsSerializer
    permission_classes = []
    authentication_classes = []


class AboutUsCreateView(generics.CreateAPIView):
    queryset = AboutUs.objects.all()
    serializer_class = AboutUsSerializer
    permission_classes = [IsAuthenticated]


class AboutUsDetailView(generics.RetrieveAPIView):
    queryset = AboutUs.objects.all()
    serializer_class = AboutUsSerializer
    permission_classes = []
    authentication_classes = []


class AboutUsUpdateView(generics.UpdateAPIView):
    queryset = AboutUs.objects.all()
    serializer_class = AboutUsSerializer
    permission_classes = [IsAuthenticated]


class AboutUsDeleteView(generics.DestroyAPIView):
    queryset = AboutUs.objects.all()
    serializer_class = AboutUsSerializer
    permission_classes = [IsAuthenticated]


class DepartmentListView(generics.ListAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = []
    authentication_classes = []


class DepartmentCreateView(generics.CreateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]


class DepartmentDetailView(generics.RetrieveAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = []
    authentication_classes = []


class DepartmentUpdateView(generics.UpdateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]


class DepartmentDeleteView(generics.DestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]


class TeamMemberListView(generics.ListAPIView):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    permission_classes = []
    authentication_classes = []


class TeamMemberCreateView(generics.CreateAPIView):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    permission_classes = [IsAuthenticated]


class TeamMemberDetailView(generics.RetrieveAPIView):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    permission_classes = []
    authentication_classes = []


class TeamMemberUpdateView(generics.UpdateAPIView):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    permission_classes = [IsAuthenticated]


class TeamMemberDeleteView(generics.DestroyAPIView):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    permission_classes = [IsAuthenticated]


class ContactUsListView(generics.ListAPIView):
    queryset = ContactUs.objects.all()
    serializer_class = ContactUsSerializer
    permission_classes = []
    authentication_classes = []


class ContactUsCreateView(generics.CreateAPIView):
    queryset = ContactUs.objects.all()
    serializer_class = ContactUsSerializer
    permission_classes = [IsAuthenticated]


class ContactUsDetailView(generics.RetrieveAPIView):
    queryset = ContactUs.objects.all()
    serializer_class = ContactUsSerializer
    permission_classes = []
    authentication_classes = []


class ContactUsUpdateView(generics.UpdateAPIView):
    queryset = ContactUs.objects.all()
    serializer_class = ContactUsSerializer
    permission_classes = [IsAuthenticated]


class ContactUsDeleteView(generics.DestroyAPIView):
    queryset = ContactUs.objects.all()
    serializer_class = ContactUsSerializer
    permission_classes = [IsAuthenticated]
