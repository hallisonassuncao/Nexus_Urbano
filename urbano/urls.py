from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views
urlpatterns = [
 path("status/",views.health,name="health"), path("login/",views.sign_in,name="login"), path("logout/",LogoutView.as_view(),name="logout"),
 path("",views.dashboard,name="dashboard"), path("demandas/",views.request_list,name="requests"),
 path("demandas/nova/",views.request_create,name="request_create"), path("demandas/<int:pk>/editar/",views.request_edit,name="request_edit"),
 path("demandas/<int:pk>/excluir/",views.request_delete,name="request_delete"),
 path("equipes/",views.team_list,name="teams"), path("equipes/nova/",views.team_create,name="team_create"),
 path("ordens/",views.order_list,name="orders"), path("ordens/nova/",views.order_create,name="order_create"),
]
