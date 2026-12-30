from django.http import JsonResponse

def home(request):
    return JsonResponse({
        "project": "Little Lemon",
        "menu": "/api/menu/",
        "booking": "/api/booking/"
    })
