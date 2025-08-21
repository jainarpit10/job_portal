# apps/candidates/views.py
from django.shortcuts import render
from rest_framework import generics, viewsets, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action

from apps.recruiters.serializers import UserAppliedJobsSerializer
from .models import User
from .serializers import (
    UserSerializer, LoginSerializer)
from apps.recruiters.models import RecruitersJobPost, UserAppliedJobs
from rest_framework_simplejwt.tokens import RefreshToken
from django.core.mail import send_mail


#Signup View
class SignupView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

#Login
class LoginView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data

        # generate JWT token
        refresh = RefreshToken.for_user(user)
        return Response({
            "user": UserSerializer(user).data,
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        })



#Candidate Apply Jobs
class ApplyJobView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, job_id):
        if request.user.login_as != "candidate":
            return Response({"error": "Only candidates can apply"}, status=status.HTTP_403_FORBIDDEN)

        try:
            job = RecruitersJobPost.objects.get(id=job_id)
        except RecruitersJobPost.DoesNotExist:
            return Response({"error": "Job not found"}, status=status.HTTP_404_NOT_FOUND)

        applied, created = UserAppliedJobs.objects.get_or_create(user=request.user, job=job)

        if not created:
            return Response({"message": "Already applied"}, status=status.HTTP_200_OK)

        # send_mail(
        #     subject=f"You applied for job",
        #     message=f"Hi {self.request.user.full_name},\n\nYou have successfully applied for the job.",
        #     from_email=None,
        #     recipient_list=[self.request.user.email],
        #     fail_silently=False,
        # )

        # # Send email to recruiter
        # send_mail(
        #     subject=f"New Application for job",
        #     message=f"Hi \n\n{self.request.user.full_name} has applied for your job.",
        #     from_email=None,
        #     recipient_list=[self.request.user.email],
        #     fail_silently=False,
        # )
        return Response(UserAppliedJobsSerializer(applied).data, status=status.HTTP_201_CREATED)


#Candidate’s Applied Jobs
class CandidateAppliedJobsView(generics.ListAPIView):
    serializer_class = UserAppliedJobsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserAppliedJobs.objects.filter(user=self.request.user)
    

