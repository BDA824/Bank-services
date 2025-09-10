from rest_framework import viewsets, status
from .models import User, Transaction, InfoLoan, Loan, History
from .serializers import UserSerializer, TransactionSerializer, InfoloanSerializer, LoanSerializer, HistorySerializer
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from django.db.models import Q
from rest_framework.views import APIView
from django.http import JsonResponse
from decimal import Decimal
from datetime import datetime, timedelta
from django.contrib.auth import authenticate

class UserView(viewsets.ModelViewSet):
    serializer_class = UserSerializer
    queryset = User.objects.all()

class TransactionView(viewsets.ModelViewSet):
    serializer_class = TransactionSerializer
    queryset = Transaction.objects.all()

class InfoloanView(viewsets.ModelViewSet):
    serializer_class = InfoloanSerializer
    queryset = InfoLoan.objects.all()

class LoanView(viewsets.ModelViewSet):
    serializer_class = LoanSerializer
    queryset = Loan.objects.all()

class HistoryView(viewsets.ModelViewSet):
    serializer_class = HistorySerializer
    queryset = History.objects.all()


# def LoginUser(request):
#     user = get_object_or_404(User, username=request.data['username'])
#     if user.password != request.data['password']:
#         return Response({'error': 'Invalid password'}, status=status.HTTP_400_BAD_REQUEST)
#     serializer = UserSerializer(instance=user)
#     return Response({'user': serializer.data}, status=status.HTTP_200_OK)

@api_view(['POST'])
def LoginUser(request):
    username = request.data.get('username')
    password = request.data.get('password')

    try:
        user = User.objects.get(username=username)
        if user.password != password:
            return Response({'error': 'Credenciales inválidas'}, status=status.HTTP_400_BAD_REQUEST)
        
        serializer = UserSerializer(user)
        return Response({'user': serializer.data}, status=status.HTTP_200_OK)
    except User.DoesNotExist:
        return Response({'error': 'Usuario no encontrado'}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def Register(request):

    user = User.objects.filter(
        Q(identification=request.data['identification']) | Q(phone=request.data['phone'])
    )
    if user.exists():
        return Response({'error': 'This user is already registered'}, status=status.HTTP_409_CONFLICT)
    
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()

        #Se crea la historia financiera del usuario en 0
        identification =  request.data['identification']
        new_history = History.objects.create(
            identification = identification
        )
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class TransactionForUser(APIView):
    def get(self, request, identification):


        transactions = Transaction.objects.filter(identification=identification)
        if transactions.exists():
            serializer = TransactionSerializer(transactions, many=True)
            return Response(serializer.data,status=status.HTTP_200_OK)
    
        return Response({'error': 'No transactions found'}, status=status.HTTP_404_NOT_FOUND)
    
@api_view(['POST'])
def MakeTransaction(request):
    
    try:
        # Obtener datos del request
        phone = request.data['phone']
        type_transaction = request.data['type_transaction']
        amount = request.data['amount']
        target_account = request.data['target_account']

        # Crear y guardar la transacción
        new_transaction = Transaction.objects.create(
            identification = User.objects.get(identification = request.data['identification']),
            phone = phone,
            type_transaction = type_transaction,
            amount = amount,
            target_account = target_account
        )

        # Actualizar el balance del usuario
        user = User.objects.get(identification = request.data['identification'])
        amt = Decimal(str(amount))
        history = History.objects.get(identification = user.identification)
        if type_transaction == 'Deposit':
            user.balance += amt
            print("Esta es la historia que encontre", history.incomes_monthly)
            history.incomes_monthly += amt
        elif type_transaction == 'Withdrawal' or type_transaction == 'Transfer':
            if user.balance < amt:
                return Response({'error': 'insufficient funds'}, status=status.HTTP_400_BAD_REQUEST)
            user.balance -= amt
            history.expenses_monthly += amt
        user.save()
        history.save()

        return Response(
            {'message': 'Successful transaction'},
            status=status.HTTP_201_CREATED
        )

    except ValueError as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=status.HTTP_400_BAD_REQUEST)

    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': 'An error occurred while processing the transaction',
            'message1': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@api_view(['POST'])
def ApplyLoan(request):

    try:
        amount_req = Decimal(str(request.data['amount']))

        number_quota = Decimal(str(request.data['dedline']))
        date_pay = datetime.now() + timedelta(days=30)
        method = "Cash"
        amount = amount_req / number_quota

        new_infoloan = InfoLoan.objects.create(
            number_quota = number_quota,
            date_pay = date_pay,
            method = method,
            amount = amount
        )

        identification = User.objects.get(id = request.data['identification'])
        type_loan = request.data['type_loan']
        state = "Pending"
        date_request = datetime.now()
        dedline = request.data['dedline']
        incomes_monthly = Decimal(str(request.data['incomes_monthly']))
        expenses_monthly = Decimal(str(request.data['expenses_monthly']))
        id_payment = new_infoloan

        new_applyloan = Loan.objects.create(
            identification = identification,
            type_loan = type_loan,
            state = state,
            date_request = date_request,
            dedline = dedline,
            amount = amount_req,
            incomes_monthly = incomes_monthly,
            expenses_monthly = expenses_monthly,
            id_payment = id_payment
        )
        
        return Response({'message': 'Credit application was successfully created.'}, status=status.HTTP_201_CREATED)
    
    except ValueError as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=400)

    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        })
    
@api_view(['POST'])
def FinancialHistory(request):

    identification = request.data['identification']

    history = get_object_or_404(History, identification=identification)
    serializer = HistorySerializer(history)
    return Response(serializer.data,status=status.HTTP_200_OK)

class LoanForUser(APIView):
    def get(self, request, identification):


        loans = Loan.objects.filter(identification=identification)
        if loans.exists():
            serializer = LoanSerializer(loans, many=True)
            return Response(serializer.data,status=status.HTTP_200_OK)
    
        return Response({'error': 'No loans found'}, status=status.HTTP_404_NOT_FOUND)