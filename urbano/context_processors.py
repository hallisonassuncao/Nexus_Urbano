from datetime import timedelta
from django.urls import reverse
from django.utils import timezone
from .models import Request, WorkOrder


def notifications(request):
    """Alertas do sino do topo: pendências reais do sistema."""
    user = getattr(request, "user", None)
    if not user or not user.is_authenticated:
        return {}

    items = []
    today = timezone.localdate()

    high = Request.objects.filter(priority=Request.Priority.HIGH).exclude(status=Request.Status.DONE)
    for r in high[:3]:
        items.append({"kind": "high", "title": r.title,
                      "text": f"{r.protocol} · prioridade alta · {r.status}",
                      "url": reverse("request_edit", args=[r.pk])})

    open_count = Request.objects.filter(status=Request.Status.OPEN).count()
    if open_count:
        items.append({"kind": "open",
                      "title": f"{open_count} demanda(s) aguardando ação",
                      "text": "Demandas com status aberta",
                      "url": reverse("requests") + "?status=" + Request.Status.OPEN.value})

    due = (WorkOrder.objects.exclude(status=WorkOrder.Status.DONE)
           .filter(scheduled_for__lte=today + timedelta(days=2)).order_by("scheduled_for")[:3])
    for o in due:
        when = o.scheduled_for.strftime("%d/%m")
        text = f"Atrasada desde {when}" if o.scheduled_for < today else f"Prevista para {when}"
        items.append({"kind": "order", "title": o.title, "text": text, "url": reverse("orders")})

    return {"notif": {"items": items, "total": len(items)}}
