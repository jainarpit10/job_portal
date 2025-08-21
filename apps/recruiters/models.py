from django.db import models
from apps.candidates.models import User

# Create your models here.
class RecruitersJobPost(models.Model):
    recruiter = models.ForeignKey(User, on_delete=models.SET_NULL,null=True,related_name="job_posts")
    job_title = models.CharField(max_length=50,blank=True, null=True)
    job_description =  models.TextField()
    created_at = models.DateField(auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = "job_posts"

    def __str__(self):
        return self.job_title
    

class UserAppliedJobs(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,related_name="applied_jobs")
    job = models.ForeignKey(RecruitersJobPost, on_delete=models.SET_NULL,null=True,related_name="applications")
    created_at = models.DateField(auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)


    class Meta:
        db_table = "applied_jobs"
        unique_together = ("user", "job")

    def __str__(self):
        return f"{self.user.email} - {self.job.job_title}"