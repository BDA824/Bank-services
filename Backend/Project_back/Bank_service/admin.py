from django.contrib import admin
from .models import User, Transaction, InfoLoan, Loan, History

admin.site.register(User)
admin.site.register(Transaction)
admin.site.register(History)
admin.site.register(Loan)
admin.site.register(InfoLoan)