from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid

class Account(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    def __str__(self):
        return self.username