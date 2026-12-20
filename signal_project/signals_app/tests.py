from django.test import TestCase

# Create your tests here.
from django.db import transaction
from .models import Employee, EmployeeLog
import threading


class SignalTest(TestCase):

    def test_signal(self):

        print("Caller Thread ID:", threading.get_ident())

        print("Before creating employee")

        employee = Employee.objects.create(name="Rahul")

        print("After creating employee rahul",employee)

        self.assertTrue(
            EmployeeLog.objects.filter(
                message="Employee Rahul created"
            ).exists()
        )

    def test_transaction(self):

        try:
            with transaction.atomic():
                Employee.objects.create(name="Amit")
                print("After creating employee amit",employee)
                # Force rollback ke liye
                raise Exception("Rollback transaction")

        except Exception:
            pass

        self.assertFalse(
            Employee.objects.filter(name="Amit").exists()
        )

        self.assertFalse(
            EmployeeLog.objects.filter(
                message="Employee Amit created"
            ).exists()
        )