from xml.dom import VALIDATION_ERR

from django.core.exceptions import ValidationError
from django.db import models
import uuid
# Create your models here.
class Project(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    description = models.TextField(default=None, null=True, blank=True)
    start_date = models.DateField(default=None, null=True, blank=True)
    owner = models.ForeignKey('accounts.Account', on_delete=models.CASCADE, related_name='projects')

    def __str__(self):
        return self.name

    def delete(self, *args, **kwargs):
        if self.places.filter(is_visited=True).exists():
            raise ValidationError("Cannot delete, you still have a place to visit")
        super().delete(*args, **kwargs)

class Place(models.Model):
    id = models.CharField(max_length=255, primary_key=True)
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class ProjectPlace(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='places')
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name='projects')
    is_visited = models.BooleanField(default=False)
    notes = models.TextField(default=None, null=True, blank=True)

    class Meta:
        unique_together = ('project', 'place')
    def __str__(self):
        return f"{self.project.name} - {self.place.name} | {self.project.owner.username}"