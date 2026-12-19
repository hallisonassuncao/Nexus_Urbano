from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
from urbano.models import Team, Request, WorkOrder

class Command(BaseCommand):
    help = "Cria dados demonstrativos para o Nexus Urbano."
    def handle(self, *args, **options):
        teams = []
        for name, specialty, members in [
            ("Equipe Luz Norte","Iluminação pública",6),
            ("Equipe ViaSul","Vias e pavimentação",8),
            ("Equipe Cidade Limpa","Limpeza urbana",10),
            ("Equipe Drenagem","Drenagem e manutenção",5),
        ]:
            team, _ = Team.objects.get_or_create(name=name, defaults={"specialty":specialty,"members":members})
            teams.append(team)
        examples = [
            ("Substituição de luminárias na avenida central","Iluminação","Asa Norte","Alta","Em andamento",teams[0]),
            ("Reparo de pavimento em via coletora","Vias","Taguatinga","Alta","Aberta",teams[1]),
            ("Retirada de resíduos em área pública","Limpeza","Águas Claras","Média","Concluída",teams[2]),
            ("Inspeção de boca de lobo","Drenagem","Ceilândia","Média","Em andamento",teams[3]),
            ("Adequação de calçada acessível","Acessibilidade","Plano Piloto","Baixa","Aberta",teams[1]),
            ("Manutenção preventiva de iluminação","Iluminação","Guará","Baixa","Concluída",teams[0]),
            ("Recuperação de trecho asfáltico","Vias","Samambaia","Alta","Aberta",teams[1]),
        ]
        for title, category, neighborhood, priority, status, team in examples:
            obj, created = Request.objects.get_or_create(title=title, defaults={
                "description":f"Registro demonstrativo: {title.lower()}. Avaliar e encaminhar para a equipe responsável.",
                "category":category,"neighborhood":neighborhood,"priority":priority,"status":status,"team":team
            })
        WorkOrder.objects.get_or_create(title="Ronda técnica de iluminação", defaults={"team":teams[0],"scheduled_for":timezone.localdate()+timedelta(days=1),"status":"Planejada"})
        WorkOrder.objects.get_or_create(title="Operação tapa-buracos", defaults={"team":teams[1],"scheduled_for":timezone.localdate()+timedelta(days=2),"status":"Em execução"})
        self.stdout.write(self.style.SUCCESS("Dados demonstrativos criados/confirmados."))
