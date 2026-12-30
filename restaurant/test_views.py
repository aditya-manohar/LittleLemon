from rest_framework.test import APITestCase
from rest_framework import status
from .models import Menu, Booking
from datetime import date


class MenuViewTest(APITestCase):
    def test_menu_list(self):
        Menu.objects.create(
            title="Greek Salad",
            price=12.50,
            inventory=10
        )
        response = self.client.get("/api/menu/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)


class BookingViewTest(APITestCase):
    def test_booking_list(self):
        Booking.objects.create(
            name="John",
            guests=2,
            booking_date=date(2027, 1, 15)
        )
        response = self.client.get("/api/booking/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
