from django.contrib import admin
from rest_framework import serializers
from .models import Checklist

admin.site.register(Checklist)

class ChecklistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Checklist
        fields = "__all__"

