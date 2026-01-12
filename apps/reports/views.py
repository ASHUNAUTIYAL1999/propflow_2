from django.shortcuts import render
from django.core.exceptions import PermissionDenied
from django.db.models import Sum

from apps.crm.models import Lead
from apps.sales.models import Booking
from apps.payments.models import Payment
from apps.projects.models import Project


def dashboard_view(request):
    # 🔐 Authentication check
    if not request.user.is_authenticated:
        raise PermissionDenied

    # 🔐 Role-based access
    if not request.user.is_superuser and request.user.role not in ['ADMIN', 'MANAGER']:
        raise PermissionDenied

    # 📊 Dashboard metrics
    context = {
        "total_leads": Lead.objects.count(),
        "total_bookings": Booking.objects.count(),
        "total_projects": Project.objects.count(),
        "total_revenue": Payment.objects.aggregate(
            total=Sum('amount_paid')
        )['total'] or 0,
    }

    # ✅ ALWAYS return HttpResponse
    return render(request, "reports/dashboard.html", context)
