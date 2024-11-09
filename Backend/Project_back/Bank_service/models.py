from django.db import models
import uuid

class User(models.Model):
    identification = models.IntegerField()
    name = models.CharField(max_length=200)
    username = models.CharField(max_length=200)
    password = models.CharField(max_length=20)
    mail = models.EmailField(unique=True) # Campo de email de acceso
    phone = models.IntegerField()
    address = models.CharField(max_length=200)
    type_account = models.CharField(max_length=50)
    balance = models.DecimalField(max_digits=10, decimal_places=2, blank=True, default=0) # Campo de tipo decimal
    
    def __str__(self):
        return self.name

class Transaction(models.Model):
    id_transaction = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    identification = models.ForeignKey(User, on_delete=models.CASCADE)
    phone = models.IntegerField()
    type_transaction = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True) # Campo de tipo decimal
    target_account = models.IntegerField(blank=True)

    def __str__(self):
        return self.type_transaction

class InfoLoan(models.Model):
    id_payment = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    number_quota = models.IntegerField()
    date_pay = models.DateField()
    method = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True) # Campo de tipo decimal

    def __str__(self):
        return self.method

class Loan(models.Model):
    id_loan = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    identification = models.ForeignKey(User, on_delete=models.CASCADE)
    type_loan = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    date_request = models.DateField(auto_now_add=True)
    dedline = models.IntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    incomes_monthly = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    expenses_monthly = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    id_payment = models.ForeignKey(InfoLoan, on_delete=models.CASCADE)

    def __str__(self):
        return self.type_loan

class History(models.Model):
    identification = models.IntegerField()
    incomes_monthly = models.DecimalField(max_digits=10, decimal_places=2, blank=True, default=0)
    expenses_monthly = models.DecimalField(max_digits=10, decimal_places=2, blank=True, default=0)