from django.test import TestCase
from rest_framework.test import APITestCase
from .models import User, History
from rest_framework import status


class LoginUserTest(APITestCase):

    def setUp(self):
        self.user = User.objects.create(
        identification=123456,
        name='Ferney',
        username='ferney',
        password='123456',
        mail='ferney@example.com',
        phone=1234567890,
        address='Calle 123',
        type_account='ahorros'
    )

    def test_login_exitoso(self):
        response = self.client.post('/api/login/', {'username': 'ferney', 'password': '123456'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('user', response.data)

    def test_login_con_password_invalido(self):
        response = self.client.post('/api/login/', {'username': 'ferney', 'password': 'wrong'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

class RegisterUserTest(APITestCase):

    def setUp(self):
        self.register_url = '/api/register/'

        self.user_data = {
            'identification': 123456789,
            'name': 'Ferney',
            'username': 'ferneyavila',
            'password': '123456',
            'mail': 'ferney@example.com',
            'phone': 3100000000,
            'address': 'Calle 123',
            'type_account': 'Ahorros'
        }

    def test_register_user_successfully(self):
        response = self.client.post(self.register_url, self.user_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='ferneyavila').exists())
        self.assertTrue(History.objects.filter(identification=123456789).exists())

    def test_register_existing_user_conflict(self):
        self.client.post(self.register_url, self.user_data, format='json')
        response = self.client.post(self.register_url, self.user_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
        self.assertIn('error', response.data)

class MakeTransactionTest(APITestCase):

    def setUp(self):
        self.maketransaction_url = '/api/make-transaction/'

        self.user_data = {
            'identification': 123456789,
            'name': 'Ferney',
            'username': 'ferneyavila',
            'password': '123456',
            'mail': 'ferney@example.com',
            'phone': 3100000000,
            'address': 'Calle 123',
            'type_account': 'Ahorros',
            'balance': 0.00
        }
        self.transaction = {
            'identification': 123456789,
            'phone': 3100000000,
            'type_transaction': 'Deposit',
            'amount': 125,
            'target_account': 3150000000
        }

    def test_transaction_done_deposit(self):
        # Crear usuario e historia financiera
        User.objects.create(**self.user_data)
        History.objects.create(identification=self.user_data['identification'])

        # Realizar transacción
        response = self.client.post(self.maketransaction_url, self.transaction, format='json')

        # Verificar respuesta
        print(response.content)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        # Verificar saldo actualizado
        user = User.objects.get(identification=123456789)
        self.assertEqual(user.balance, 125.00)

        # Verificar historia financiera actualizada
        history = History.objects.get(identification=123456789)
        self.assertEqual(history.incomes_monthly, 125.00)

