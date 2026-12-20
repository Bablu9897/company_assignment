from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Employee, EmployeeLog
import threading
import time


@receiver(post_save, sender=Employee)
def employee_created(sender, instance, created, **kwargs):

    if created:
        print("Signal receiver started")

        # Question 1: Synchronous wala
        time.sleep(2)

        print("Signal receiver completed")

        # Question 2: Thread wala proof
        print("Receiver Thread ID:", threading.get_ident())

        # Question 3: Database transaction proof
        EmployeeLog.objects.create(
            message=f"Employee {instance.name} created"
        )