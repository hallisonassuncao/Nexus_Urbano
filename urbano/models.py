from django.conf import settings
from django.db import models

class Team(models.Model):
    name = models.CharField("Nome da equipe", max_length=100)
    specialty = models.CharField("Especialidade", max_length=120)
    members = models.PositiveIntegerField("Integrantes", default=1)
    active = models.BooleanField("Ativa", default=True)
    def __str__(self): return self.name
    class Meta: verbose_name = "Equipe"; verbose_name_plural = "Equipes"; ordering = ["name"]

class Request(models.Model):
    class Category(models.TextChoices):
        LIGHT = "Iluminação", "Iluminação pública"
        ROAD = "Vias", "Vias e pavimentação"
        CLEAN = "Limpeza", "Limpeza urbana"
        DRAIN = "Drenagem", "Drenagem"
        ACCESS = "Acessibilidade", "Acessibilidade"
        OTHER = "Outros", "Outros"
    class Priority(models.TextChoices):
        HIGH = "Alta", "Alta"
        MEDIUM = "Média", "Média"
        LOW = "Baixa", "Baixa"
    class Status(models.TextChoices):
        OPEN = "Aberta", "Aberta"
        PROGRESS = "Em andamento", "Em andamento"
        DONE = "Concluída", "Concluída"
    protocol = models.CharField("Protocolo", max_length=20, unique=True, blank=True)
    title = models.CharField("Título", max_length=160)
    description = models.TextField("Descrição")
    category = models.CharField("Categoria", max_length=30, choices=Category.choices, default=Category.OTHER)
    neighborhood = models.CharField("Região / bairro", max_length=100)
    address = models.CharField("Endereço", max_length=180, blank=True)
    priority = models.CharField("Prioridade", max_length=10, choices=Priority.choices, default=Priority.MEDIUM)
    status = models.CharField("Status", max_length=20, choices=Status.choices, default=Status.OPEN)
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True, blank=True, related_name="requests")
    created_at = models.DateTimeField("Criada em", auto_now_add=True)
    updated_at = models.DateTimeField("Atualizada em", auto_now=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    def save(self, *args, **kwargs):
        if not self.protocol:
            from django.utils import timezone
            self.protocol = "NX-" + timezone.now().strftime("%y%m%d%H%M%S") + str(Request.objects.count()+1).zfill(2)
        super().save(*args, **kwargs)
    def __str__(self): return f"{self.protocol} · {self.title}"
    class Meta: verbose_name = "Demanda urbana"; verbose_name_plural = "Demandas urbanas"; ordering = ["-created_at"]

class WorkOrder(models.Model):
    class Status(models.TextChoices):
        PLANNED = "Planejada", "Planejada"
        ACTIVE = "Em execução", "Em execução"
        DONE = "Finalizada", "Finalizada"
    title = models.CharField("Serviço", max_length=150)
    request = models.ForeignKey(Request, on_delete=models.SET_NULL, null=True, blank=True, related_name="work_orders")
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True, blank=True)
    scheduled_for = models.DateField("Data prevista")
    status = models.CharField("Status", max_length=20, choices=Status.choices, default=Status.PLANNED)
    notes = models.TextField("Observações", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
    class Meta: verbose_name = "Ordem de serviço"; verbose_name_plural = "Ordens de serviço"; ordering = ["scheduled_for"]

class ActivityLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=180)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-created_at"]
