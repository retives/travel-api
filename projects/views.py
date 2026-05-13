from sqlite3 import IntegrityError

import rest_framework
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError
from .models import Project, ProjectPlace, Place
from .serializers import ProjectSerializer, ProjectPlaceSerializer
from .utils import fetch_place_by_id, search_places
from rest_framework.decorators import action
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema
from rest_framework import serializers
class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    @extend_schema(summary="List all projects for the authenticated user")
    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)

    @extend_schema(summary="Create a project with places")
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @extend_schema(summary="Delete the project and all its places")
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        if instance.places.filter(is_visited=True).exists():
            raise ValidationError({"error": "Cannot delete project with visited places."})
        return super().destroy(request, *args, **kwargs)

class ProjectPlaceViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectPlaceSerializer

    @extend_schema(summary="List all project places for the authenticated user")
    def get_queryset(self):
        return ProjectPlace.objects.filter(project__owner=self.request.user)

    @extend_schema(summary="Add a single place to this project")
    @action(detail=True, methods=['post'])
    def perform_create(self, serializer):
        place_id = self.request.data.get('place_id')
        project_id = self.request.data.get('project')

        api_data = fetch_place_by_id(place_id)
        if not api_data:
            raise serializers.ValidationError({"place_id":"Place not found in external API."})


        place_obj, _ = Place.objects.get_or_create(
            id=place_id,
            defaults={'name': api_data.get('title')}
        )
        try:
            serializer.save(place=place_obj)
        except IntegrityError:
            raise serializers.ValidationError({"place_id":"Place already exists in this project."})