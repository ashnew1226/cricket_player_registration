from django.db import models

class Player(models.Model):
    PLAYER_TYPES = [
        ('Batsman', 'Batsman'),
        ('Bowler', 'Bowler'),
        ('All-Rounder', 'All-Rounder'),
    ]

    name = models.CharField(max_length=100)
    village = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='player_photos/')
    mobile = models.CharField(max_length=15)
    player_type = models.CharField(max_length=20, choices=PLAYER_TYPES)

    # Payment info
    txn_id = models.CharField(max_length=50, blank=True, null=True)  # UPI transaction ID
    payment_status = models.CharField(max_length=20, default='Pending')  # Pending / Paid

    def __str__(self):
        return self.name
