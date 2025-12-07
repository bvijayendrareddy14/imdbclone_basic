from rest_framework import serializers 

from .models import StreamingPlatform, Review, MotionPicture


class reviewSerializer(serializers.ModelSerializer):

    class Meta:
        model = Review
        fields = "__all__"
    
class pictureSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = MotionPicture
        fields = "__all__"
    Rating = serializers.SerializerMethodField()
    reviews = reviewSerializer(many = True, read_only = True)

    def get_Rating(self, object):
        ratings = object.reviews.all().count()
        sum_reviews = 0
        if ratings == 0:
            return 0
        for review in object.reviews.all():
            sum_reviews = sum_reviews + review.rating
        avg_rating = sum_reviews/ratings
        return avg_rating

class streamingplatformSerializer(serializers.ModelSerializer):
    motion_pictures = pictureSerializer(many = True, read_only = True)

    class Meta:
        model = StreamingPlatform
        fields = "__all__"