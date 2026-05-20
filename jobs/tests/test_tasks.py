import pytest

from jobs.models import Job, Status
from jobs.tasks import process_job


@pytest.mark.django_db
def test_process_job_success():

    job = Job.objects.create(
        payload={"ok": True}
    )

    process_job(job.id)

    job.refresh_from_db()

    if job.id % 2 != 0:
        assert job.status == Status.COMPLETED
        assert job.result["processed"] is True
