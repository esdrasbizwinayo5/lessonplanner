# pages/middleware.py
from .models import PageVisit

class PageVisitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        # Ignore admin & static files
        if request.path.startswith('/admin') or request.path.startswith('/static'):
            return response

        # Correct IP handling for PythonAnywhere
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')

        if ip:
            PageVisit.objects.create(
                ip_address=ip,
                path=request.path
            )

        return response
