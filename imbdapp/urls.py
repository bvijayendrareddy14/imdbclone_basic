from django.urls import path

from .views import streamingPlatformDetail, streamingPlatformList, pictureList, picturedetail, rivewList, reviewdetail, getPictureReviews,writeReview

urlpatterns = [
    path('streamingplatform/list/', streamingPlatformList),
    path('streamingplatform/<int:pk>/', streamingPlatformDetail),
    path('picturelist/', pictureList.as_view(), name = 'picture-list'),
    path('picturedetail/<int:pk>/', picturedetail.as_view(), name = 'picture-detail'),
    path('picture/<int:pk>/review/', rivewList.as_view(), name = 'review-list'),
    path('reviewedetail/<int:pk>/', reviewdetail.as_view(), name='review-detail'),
    path('reviews/<int:pk>/reviews/', getPictureReviews, name = 'picture-review'),
    path('createmoviereview/<int:pk>/review/', writeReview, name = 'write-review'),
]