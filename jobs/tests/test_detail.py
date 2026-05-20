import pytest
from rest_framework.test import APIClient
from jobs.models import Job, Status


@pytest.mark.django_db
def test_job_detail():

    job = Job.objects.create(
        payload={"x": 1},
        status=Status.COMPLETED
    )

    client = APIClient()

    response = client.get(
        f"/api/jobs/{job.id}/"
    )

    assert response.status_code == 200
    assert response.data["id"] == job.id
    assert response.data["status"] == "COMPLETED"