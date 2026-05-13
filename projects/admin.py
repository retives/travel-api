from django.contrib import admin

from projects.models import Project, Place, ProjectPlace
# Register your models here.
admin.site.register(Project)
admin.site.register(Place)
admin.site.register(ProjectPlace)