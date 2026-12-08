from django.shortcuts import render

# Create your views here.
from rest_framework.generics import ListAPIView,CreateAPIView
from rest_framework import authentication,permissions
from review_management.serializers import ReviewSerializer
from review_management.models import Review
from course_management.models import Course


class ReviewListView(ListAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=ReviewSerializer

    def get_queryset(self):
        return Review.objects.filter(course=Course.title)

class ReviewCreateView(CreateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=ReviewSerializer

    def perform_create(self):
        course_id=self.kwargs.get("pk")