from rest_framework import status, generics
from rest_framework.response import Response
from rest_framework.views import APIView

from ..models import Job
from .serializers import JobCreateSerializer, JobSerializer
from ..tasks import process_job
from drf_spectacular.utils import extend_schema


class JobCreateAPIView(APIView):
    @extend_schema(
            request=JobCreateSerializer,
            responses=JobCreateSerializer,
        )
    
    def post(self, request):

        serializer = JobCreateSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        job = serializer.save()

        process_job.delay(job.id)

        return Response(
            JobCreateSerializer(job).data,
            status=status.HTTP_201_CREATED,
        )
    
class JobDetailView(generics.RetrieveAPIView):

    queryset = Job.objects.all()
    serializer_class = JobSerializer


class JobListAPIView(generics.ListAPIView):

    serializer_class = JobSerializer

    def get_queryset(self):

        queryset = Job.objects.all().order_by("-created_at")

        status_param = self.request.query_params.get("status")

        if status_param:
            queryset = queryset.filter(
                status=status_param
            )

        return queryset