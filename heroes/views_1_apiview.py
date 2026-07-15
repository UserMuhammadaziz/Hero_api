from django.http import Http404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Hero
from .serializers import HeroSerializer


class HeroList(APIView):
    def get(self, request):
        heroes = Hero.objects.all()
        ser = HeroSerializer(heroes, many=True)
        return Response(ser.data)

    def post(self, request):
        ser = HeroSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class HeroDetail(APIView):
    def get_object(self, pk):
        try:
            return Hero.objects.get(pk=pk)
        except Hero.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        ser = HeroSerializer(self.get_object(pk))
        return Response(ser.data)

    def put(self, request, pk):
        ser = HeroSerializer(self.get_object(pk), data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
