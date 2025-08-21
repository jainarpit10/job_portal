# apps/recruiters/views.py
from rest_framework import generics, viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .serializers import ( 
    JobPostSerializer, UserAppliedJobsSerializer
)
from apps.recruiters.models import RecruitersJobPost, UserAppliedJobs



#Job Post View (Recruiter only)
class JobPostViewSet(viewsets.ModelViewSet):
    queryset = RecruitersJobPost.objects.all()
    serializer_class = JobPostSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        if request.user.login_as != "recruiter":
            return Response({"error": "Only recruiters can post jobs"}, status=status.HTTP_403_FORBIDDEN)
        
        return super().create(request, *args, **kwargs)

    def perform_create(self, serializer):
        serializer.save(recruiter=self.request.user)


#Recruiter’s Applicants
class RecruiterApplicantsView(generics.ListAPIView):
    serializer_class = UserAppliedJobsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserAppliedJobs.objects.filter(job__recruiter=self.request.user)
