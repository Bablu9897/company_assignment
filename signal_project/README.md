# Django Signals Assignment

This project demonstrates three default behaviours of Django signals:

1. Signal receivers are called synchronously by default.
2. A synchronous signal receiver runs in the same thread as the code that sends the signal.
3. When a signal is sent inside `transaction.atomic()`, database writes made by its synchronous receiver use the same database transaction (provided they use the same database connection).

The project also contains automated tests that demonstrate these behaviours.

## Project structure

```text
signal_project/
├── manage.py
├── signal_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── signals_app/
    ├── __init__.py
    ├── apps.py
    ├── models.py
    ├── signals.py
    └── tests.py
```

## Requirements

- Python 3
- Django

Install Django:

```bash
py -m pip install django
```

## Setup and run

Run these commands from the directory containing `manage.py`:

```bash
py manage.py makemigrations
py manage.py migrate
py manage.py test signals_app
```

A successful test run should end with output similar to:

```text
Ran 2 tests in ...
OK
```

The exact thread ID and execution time will differ between runs.

## Question 1: Are Django signals synchronous or asynchronous by default?

**Answer: Django signal receivers are called synchronously by default.**

In `signals.py`, the receiver prints a message and then waits for two seconds:

```python
print("Signal receiver started")
time.sleep(2)
print("Signal receiver completed")
```

The test creates an employee:

```python
print("Before creating employee")
employee = Employee.objects.create(name="Rahul")
print("After creating employee")
```

The expected order is:

```text
Before creating employee
Signal receiver started
Signal receiver completed
After creating employee
```

The receiver completes before `Employee.objects.create()` returns to the caller. This demonstrates synchronous execution.

Django also supports asynchronous signal receivers in modern versions, but synchronous receivers are the default. This assignment demonstrates the default synchronous behaviour.

## Question 2: Do Django signals run in the same thread as the caller?

**Answer: A synchronous signal receiver normally runs in the same thread as the caller that sends the signal.**

The test prints the caller's thread ID:

```python
print("Caller Thread ID:", threading.get_ident())
```

The receiver prints its thread ID:

```python
print("Receiver Thread ID:", threading.get_ident())
```

For the synchronous receiver in this test, the two IDs should be equal, for example:

```text
Caller Thread ID: 17308
Receiver Thread ID: 17308
```

Matching IDs demonstrate that the receiver ran in the same thread as the caller.

## Question 3: Do Django signals run in the same database transaction as the caller by default?

**Answer: A signal does not automatically create a separate transaction. If a synchronous receiver performs database writes while the caller is inside `transaction.atomic()`, those writes participate in that transaction when they use the same database connection.**

The transaction test does the following:

1. Enters `transaction.atomic()`.
2. Creates an `Employee`, which triggers the `post_save` signal.
3. The signal receiver creates an `EmployeeLog`.
4. The test deliberately raises an exception.
5. The atomic block rolls back.

After the rollback, the test checks that neither the employee nor its log exists.

This demonstrates that both database writes were rolled back as part of the same transaction.

**Important:** This statement is about database operations made on the same database connection. A signal receiver that uses another database alias or an independent transaction may behave differently.


## Files to review

- `signals_app/models.py` — defines the `Employee` and `EmployeeLog` models.
- `signals_app/signals.py` — defines the `post_save` receiver and prints execution/thread information.
- `signals_app/apps.py` — imports the signals module in the app's `ready()` method so the receiver is registered.
- `signals_app/tests.py` — contains the tests for synchronous execution, thread identity, and transaction rollback.
- `signal_project/settings.py` — registers `signals_app.apps.SignalsAppConfig` in `INSTALLED_APPS`.

Make sure the app is registered only once in `INSTALLED_APPS`, for example:

```python
INSTALLED_APPS = [
    # Django applications...
    "signals_app.apps.SignalsAppConfig",
]
```

## Conclusion

The test output demonstrates that Django's default synchronous signal receiver:

- finishes before the caller continues;
- runs in the caller's thread; and
- participates in the caller's active database transaction when it uses the same database connection.

The tests passed successfully in the local environment when the output ended with `OK`.
