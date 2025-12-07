from django.shortcuts import render

# Create your views here.
from .models import StreamingPlatform, Review, MotionPicture
from .serializers import pictureSerializer, reviewSerializer, streamingplatformSerializer
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView


@api_view(['GET', 'POST'])
def streamingPlatformList(request):
    if request.method == "GET":
        streamingPlatforms = StreamingPlatform.objects.all()
        serilaizer = streamingplatformSerializer(streamingPlatforms, many = True)
        return Response(serilaizer.data, status = status.HTTP_200_OK)
    if request.method == "POST":
        serilaizer = streamingplatformSerializer(data = request.data)
        if serilaizer.is_valid():
            serilaizer.save()
            return Response(serilaizer.data, status = status.HTTP_201_CREATED)
        return Response(serilaizer.errors, status = status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT','PATCH','DELETE'])
def streamingPlatformDetail(request, pk):
    try:
        streamingPlatform = StreamingPlatform.objects.get(pk=pk)
    except streamingPlatform.DoesNotExist:
        return Response('Straming PLatform Not Found', status = status.HTTP_404_NOT_FOUND)
    
    if request.method == "GET":
        serializer = streamingplatformSerializer(streamingPlatform)
        return Response(serializer.data, status = status.HTTP_200_OK)
    
    if request.method == "PUT":
        serializer = streamingplatformSerializer(streamingPlatform,data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'PATCH':
        serializer = streamingplatformSerializer(streamingPlatform,data = request.data, partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_DAB_REQUEST)
    
    if request.method == 'DELETE':
        streamingPlatform.delete()
        return Response(status = status.HTTP_204_NO_CONTENT)    

class pictureList(ListCreateAPIView):
    queryset = MotionPicture.objects.all()
    serializer_class = pictureSerializer

class picturedetail(RetrieveUpdateDestroyAPIView):
    queryset = MotionPicture.objects.all()
    serializer_class = pictureSerializer


class rivewList(ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = reviewSerializer
    
    def get_queryset(self):
        pk = self.kwargs.get('pk')
        reviews = Review.objects.filter(motion_picture = pk)
        return reviews
    


class reviewdetail(RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = reviewSerializer


@api_view(['GET', 'POST'])
def getPictureReviews(request, pk):
    if request.method == 'GET':
        reviews = Review.objects.filter(motion_picture = pk)
        serilalizer = reviewSerializer(reviews, many = True)
        return Response(serilalizer.data, status = status.HTTP_200_OK)
    
    if request.method == 'POST':
        serializer = reviewSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save(motion_picture_id = pk)
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    


@api_view(['POST'])
def writeReview(request, pk):
    serializer = reviewSerializer(data = request.data)
    if serializer.is_valid():
        serializer.save(motion_picture_id = pk)
        return Response(serializer.data, status = status.HTTP_201_CREATED)
    return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)