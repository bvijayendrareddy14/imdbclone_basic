from django.db import models

class StreamingPlatform(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=30)
    description = models.CharField(max_length=3000)
    url = models.URLField(max_length=30)

    def __str__(self):
        return self.name
    

class MotionPicture(models.Model):
    CATEGORY_CHOICES = [
        ('MOVIE','MOVIE'),
        ('WEBSERIES','WEBSERIES'),
        ('CARTOON','CARTOON'),
        ('DOCUMENTARY','DOCUMENTARY'),
        ('ANIME','ANIME')
    ]
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=30)
    category = models.CharField(choices=CATEGORY_CHOICES, max_length=30)
    streamingPlatform = models.ForeignKey(StreamingPlatform, on_delete=models.CASCADE, related_name='motion_pictures')

    def __str__(self):
        return self.name
    

class Review(models.Model):
    id = models.AutoField(primary_key=True)
    motion_picture = models.ForeignKey(MotionPicture, on_delete=models.CASCADE, related_name='reviews')
    description = models.CharField(max_length=1000, null=True)
    rating = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"{self.motion_picture.name} - {self.rating}"
