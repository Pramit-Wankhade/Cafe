from rest_framework import viewsets
from .models import Item, Type
from .serializers import ItemSerializer, TypeSerializer


class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.select_related("type").all()
    serializer_class = ItemSerializer


class TypeViewSet(viewsets.ModelViewSet):
    queryset = Type.objects.all()
    serializer_class = TypeSerializer
