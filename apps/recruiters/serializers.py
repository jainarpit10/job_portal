# apps/candidates/serializers.py
from rest_framework import serializers
from apps.recruiters.models import RecruitersJobPost,UserAppliedJobs


#Job Post Serializer
class JobPostSerializer(serializers.ModelSerializer):
    recruiter = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = RecruitersJobPost
        fields = ["id", "recruiter", "job_title", "job_description", "created_at"]

#Applied Jobs Serializer
class UserAppliedJobsSerializer(serializers.ModelSerializer):
    job = JobPostSerializer(read_only=True)

    class Meta:
        model = UserAppliedJobs
        fields = ["id", "user", "job", "created_at"]