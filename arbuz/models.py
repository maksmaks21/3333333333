from django.db import models
from django.contrib.auth.models import User

class Room(models.Model):
    title = models.CharField(max_length=255)
    price = models.IntegerField()
    description = models.TextField(null=True, blank=True)
    capacity = models.IntegerField(default=1)
    image = models.ImageField(upload_to='rooms/', null=True, blank=True)
    TYPECHOICES = [
        ('standart', 'Standart'),
        ('lux', 'Lux'),
    ]
    type_room = models.CharField(choices=TYPECHOICES, max_length=50, default='standart')
    def __str__(self):
        return self.title
    
class Reservation(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    persone = models.IntegerField(default=1)
    phone_number = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Reservation for {self.user.username} und room {self.room.title}"