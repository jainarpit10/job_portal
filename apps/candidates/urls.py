# apps/candidates/urls.py
from django.urls import path, include
from .views import SignupView, LoginView, ApplyJobView, CandidateAppliedJobsView

urlpatterns = [
    path("signup/", SignupView.as_view(), name="signup"),
    path("login/", LoginView.as_view(), name="login"),
    path("apply/<int:job_id>/", ApplyJobView.as_view(), name="apply-job"),
    path("applied-jobs/", CandidateAppliedJobsView.as_view(), name="applied-jobs"),
]
