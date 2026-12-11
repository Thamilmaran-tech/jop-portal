from django.contrib import admin
from django.urls import path
from .views import apply_job, basic_login, hello_api, job_list, register_user

urlpatterns = [
    path("api/admin/", admin.site.urls),
    path("api/hello/", hello_api),
    path("api/register/", register_user),
    path("api/login/", basic_login),
    path("api/jobs/", job_list),
    path("api/apply/", apply_job),
]
