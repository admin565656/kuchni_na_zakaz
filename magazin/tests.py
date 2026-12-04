from django.test import TestCase
from django.urls import reverse
from .models import Category, Product, Order, OrderItem

class ShopTests(TestCase):
    def setUp(self):
        # Создаем тестовые данные
        self.category = Category.objects.create(name="Тестовая категория", slug="test-category")
        self.product = Product.objects.create(
            category=self.category,
            name="Тестовая кухня",
            price=1000.00,
            is_available=True
        )

    def test_product_list_view(self):
        # Проверяем, что главная страница открывается (код 200)
        response = self.client.get(reverse('product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Тестовая кухня")

    def test_cart_add(self):
        # Проверяем, что при добавлении товара он появляется в сессии (корзине)
        response = self.client.get(reverse('cart_add', args=[self.product.id]))
        self.assertEqual(response.status_code, 302) # Должен быть редирект на корзину
        cart = self.client.session['cart']
        self.assertEqual(cart[str(self.product.id)], 1)

    def test_order_creation(self):
        # Проверяем, что заказ создается и привязывается к пользователю
        from django.contrib.auth.models import User
        user = User.objects.create_user(username='testuser', password='password123')
        self.client.login(username='testuser', password='password123')
        
        # ВАЖНО: Сначала кладем товар в корзину, иначе сработает редирект!
        self.client.get(reverse('cart_add', args=[self.product.id]))
        
        response = self.client.post(reverse('order_create'), {
            'first_name': 'Иван',
            'last_name': 'Иванов',
            'email': 'test@test.ru',
            'phone': '1234567890',
            'address': 'г. Тула, ул. Ленина, д. 1'
        })
        self.assertEqual(response.status_code, 200) # Страница успешного заказа
        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(Order.objects.first().user.username, 'testuser')

    def test_profile_requires_login(self):
        # Проверяем, что в личный кабинет нельзя зайти без авторизации
        response = self.client.get(reverse('profile'))
        self.assertEqual(response.status_code, 302) # Должен перекинуть на страницу входа