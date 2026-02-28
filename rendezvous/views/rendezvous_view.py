from rest_framework.viewsets import ModelViewSet
from rendezvous.models import Rendezvous
from rendezvous.serializers.rendezvous_serializer import RendezvousSerializer


class RendezvousViewSet(ModelViewSet):
    serializer_class = RendezvousSerializer


    def get_queryset(self):
        queryset = Rendezvous.objects.all()

        patient_id = self.request.query_params.get('patient')
        medecin_id = self.request.query_params.get('medecin')

        if patient_id is not None:
            queryset = queryset.filter(patient_id=patient_id)

        if medecin_id:
            queryset = queryset.filter(creneau__medecin_id=medecin_id)

        return queryset

    def perform_destroy(self, instance):
        # 1. On récupère le créneau lié à ce rendez-vous
        creneau = instance.creneau

        # 2. On le remet en disponible
        creneau.est_disponible = True
        creneau.save()

        # 3. On supprime effectivement le rendez-vous
        instance.delete()
