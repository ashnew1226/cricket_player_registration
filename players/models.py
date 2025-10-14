from django.db import models

class Player(models.Model):
    name = models.CharField(max_length=100)
    village = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='player_photos/')
    mobile = models.CharField(max_length=15)
    player_type = models.CharField(max_length=20, choices=[
        ('Batsman', 'Batsman'),
        ('Bowler', 'Bowler'),
        ('All-Rounder', 'All-Rounder'),
    ])
    razorpay_order_id = models.CharField(max_length=100, blank=True, null=True)
    razorpay_payment_id = models.CharField(max_length=100, blank=True, null=True)
    razorpay_signature = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name
