import time

from celery import shared_task
from django.db import transaction

from .models import Job, Status


@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=True, retry_kwargs={"max_retries": 3})
def process_job(self, job_id):

    try:

        with transaction.atomic():

            job = (
                Job.objects
                .select_for_update()
                .get(id=job_id)
            )

            if job.status == Status.COMPLETED:
                return

            job.status = Status.PROCESSING
            job.save(update_fields=["status"])

        time.sleep(5)

        # simulate random failure
        if job_id % 2 == 0:
            raise Exception("simulated failure")

        job.result = {
            "processed": True
        }

        job.status = Status.COMPLETED

        job.save(
            update_fields=[
                "status",
                "result",
            ]
        )

    except Exception as exc:

        job = Job.objects.get(id=job_id)

        if self.request.retries >= self.max_retries:

            job.status = Status.FAILED
            job.error = str(exc)

            job.save(
                update_fields=[
                    "status",
                    "error",
                ]
            )

        raise