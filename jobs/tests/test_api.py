import pytest
from rest_framework.test import APIClient
from jobs.models import Job


@pytest.mark.django_db
def test_create_job():

    client = APIClient()

    payload = {
        "payload": {
            "name": "amin"
        }
    }

    response = client.post(
        "/api/jobs/create/",
        payload,
        format="json"
    )

    assert response.status_code == 201
    assert Job.objects.count() == 1

    job = Job.objects.first()

    assert job.status == "PENDING"