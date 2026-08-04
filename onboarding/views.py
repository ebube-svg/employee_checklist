from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Checklist
from .serializers import ChecklistSerializer


class ChecklistViewSet(viewsets.ModelViewSet):
    queryset = Checklist.objects.all()
    serializer_class = ChecklistSerializer

    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):
        checklist = self.get_object()
        checklist.completed = True
        checklist.completed_at = timezone.now()
        checklist.save()

        return Response(
            {
                "message": "Checklist completed successfully",
                "completed_at": checklist.completed_at,
            },
            status=status.HTTP_200_OK,
        )
