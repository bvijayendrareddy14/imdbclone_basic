from django.contrib import admin

# Register your models here.


from .models import StreamingPlatform, MotionPicture, Review

admin.site.register(StreamingPlatform)
admin.site.register(MotionPicture)
admin.site.register(Review)

