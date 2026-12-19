from django import forms
from .models import Request, Team, WorkOrder
class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ["title","description","category","neighborhood","address","priority","status","team"]
        widgets = {"description": forms.Textarea(attrs={"rows":4}), "team": forms.Select()}
class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ["name","specialty","members","active"]
class WorkOrderForm(forms.ModelForm):
    class Meta:
        model = WorkOrder
        fields = ["title","request","team","scheduled_for","status","notes"]
        widgets = {"scheduled_for": forms.DateInput(attrs={"type":"date"}), "notes": forms.Textarea(attrs={"rows":3})}
