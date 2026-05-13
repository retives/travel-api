from rest_framework import serializers
from .models import Project, Place, ProjectPlace
from projects.utils import fetch_place_by_id


class PlaceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Place
        fields = ['id', 'name']

class ProjectPlaceSerializer(serializers.ModelSerializer):
    place_name = serializers.CharField(source='place.name', read_only=True)
    place_id = serializers.CharField(source='place.id', read_only=True)

    class Meta:
        model = ProjectPlace
        fields = ['id', 'place_id', 'place_name', 'is_visited', 'notes']
    def validate(self, data):
        project = data.get('project')

        if project.places.count() >= 10:
            raise serializers.ValidationError("A project can have a maximum of 5 places.")
        return data


class ProjectSerializer(serializers.ModelSerializer):
    selected_place_ids = serializers.ListField(
        child=serializers.CharField(),
        write_only=True,
        required=False
    )
    places = ProjectPlaceSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'start_date', 'owner', 'places', 'selected_place_ids']
        read_only_fields = ['owner']

    def create(self, validated_data):
        place_ids = validated_data.pop('selected_place_ids', [])
        project = Project.objects.create(**validated_data)

        for p_id in place_ids:
            api_data = fetch_place_by_id(p_id)
            if api_data:
                place_obj, _ = Place.objects.get_or_create(
                    id=p_id,
                    defaults={'name': api_data.get('title')}
                )
                ProjectPlace.objects.create(project=project, place=place_obj)
        return project


class ProjectCreateSerializer(serializers.ModelSerializer):
    place_ids = serializers.ListField(
        child=serializers.CharField(),
        write_only=True,
        required=False
    )

    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'start_date', 'place_ids']

    def create(self, validated_data):
        place_ids = validated_data.pop('place_ids', [])
        project = Project.objects.create(**validated_data)

        for p_id in place_ids:
            api_data = fetch_place_by_id(p_id)
            if api_data:
                place_obj, _ = Place.objects.get_or_create(
                    id=p_id,
                    defaults={'name': api_data.get('title', 'Unknown Place')}
                )
                ProjectPlace.objects.create(project=project, place=place_obj)
        return project

    def validate_place_ids(self, value):
        if len(value) > 10:
            raise serializers.ValidationError("You cannot add more than 10 places to a project.")
        return value