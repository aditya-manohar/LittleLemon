from django.test import TestCase
from datetime import date
from .models import Menu, Booking


class MenuModelTest(TestCase):
    def test_menu_creation(self):
        item = Menu.objects.create(
            title="Greek Salad",
            price=12.50,
            inventory=10
        )
        self.assertEqual(str(item), "Greek Salad")
        self.assertEqual(item.inventory, 10)


class BookingModelTest(TestCase):
    def test_booking_creation(self):
        booking = Booking.objects.create(
            name="John",
            guests=2,
            booking_date=date(2027, 1, 15)
        )
        self.assertEqual(str(booking), "John")
        self.assertEqual(booking.guests, 2)
