from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.db import connection
from django.db.models import Count
from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Request, Team, WorkOrder, ActivityLog
from .forms import RequestForm, TeamForm, WorkOrderForm

def sign_in(request):
    if request.user.is_authenticated: return redirect("dashboard")
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user()); return redirect("dashboard")
    return render(request, "registration/login.html", {"form": form})

@login_required
def dashboard(request):
    qs = Request.objects.all()
    status_data = [{"label": label, "value": qs.filter(status=label).count()} for label, _ in Request.Status.choices]
    category_data = list(qs.values("category").annotate(total=Count("id")).order_by("-total"))
    context = {
        "total": qs.count(), "open_count": qs.filter(status=Request.Status.OPEN).count(),
        "progress_count": qs.filter(status=Request.Status.PROGRESS).count(),
        "done_count": qs.filter(status=Request.Status.DONE).count(),
        "high_count": qs.filter(priority=Request.Priority.HIGH).exclude(status=Request.Status.DONE).count(),
        "teams_count": Team.objects.filter(active=True).count(),
        "recent": qs.select_related("team")[:6],
        "orders": WorkOrder.objects.select_related("team").exclude(status=WorkOrder.Status.DONE)[:5],
        "status_data": status_data, "category_data": category_data,
        "activities": ActivityLog.objects.select_related("user")[:5],
    }
    return render(request, "urbano/dashboard.html", context)

@login_required
def request_list(request):
    qs = Request.objects.select_related("team")
    term = request.GET.get("q","").strip()
    status = request.GET.get("status","")
    if term: qs = qs.filter(title__icontains=term) | qs.filter(protocol__icontains=term) | qs.filter(neighborhood__icontains=term)
    if status: qs = qs.filter(status=status)
    return render(request, "urbano/requests.html", {"items": qs, "term":term, "selected_status":status, "statuses":Request.Status.choices})

@login_required
def request_create(request):
    form = RequestForm(request.POST or None)
    if form.is_valid():
        obj = form.save(commit=False); obj.created_by=request.user; obj.save()
        ActivityLog.objects.create(user=request.user, action=f"Registrou a demanda {obj.protocol}")
        messages.success(request, "Demanda registrada com sucesso.")
        return redirect("requests")
    return render(request, "urbano/form.html", {"form":form,"heading":"Nova demanda","eyebrow":"OPERAÇÃO URBANA","back":"requests"})

@login_required
def request_edit(request, pk):
    obj=get_object_or_404(Request,pk=pk); form=RequestForm(request.POST or None,instance=obj)
    if form.is_valid():
        form.save(); ActivityLog.objects.create(user=request.user,action=f"Atualizou a demanda {obj.protocol}")
        messages.success(request,"Demanda atualizada."); return redirect("requests")
    return render(request,"urbano/form.html",{"form":form,"heading":"Editar demanda","eyebrow":obj.protocol,"back":"requests"})

@login_required
def request_delete(request, pk):
    obj=get_object_or_404(Request,pk=pk)
    if request.method=="POST":
        protocol=obj.protocol; obj.delete(); ActivityLog.objects.create(user=request.user,action=f"Removeu a demanda {protocol}")
        messages.success(request,"Demanda removida."); return redirect("requests")
    return render(request,"urbano/confirm_delete.html",{"item":obj})

@login_required
def team_list(request):
    return render(request,"urbano/teams.html",{"items":Team.objects.annotate(total=Count("requests"))})
@login_required
def team_create(request):
    form=TeamForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request,"Equipe cadastrada."); return redirect("teams")
    return render(request,"urbano/form.html",{"form":form,"heading":"Nova equipe","eyebrow":"GESTÃO DE EQUIPES","back":"teams"})

@login_required
def order_list(request):
    return render(request,"urbano/orders.html",{"items":WorkOrder.objects.select_related("team","request")})
@login_required
def order_create(request):
    form=WorkOrderForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request,"Ordem de serviço criada."); return redirect("orders")
    return render(request,"urbano/form.html",{"form":form,"heading":"Nova ordem de serviço","eyebrow":"PLANEJAMENTO","back":"orders"})

@never_cache
def health(request):
    """Verificação de saúde usada pelo indicador do topo: testa o banco de dados."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except Exception:
        return JsonResponse({"status": "degraded"}, status=503)
    return JsonResponse({"status": "ok"})
