from django import forms
from .models import Player

class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ['name', 'village', 'photo', 'mobile', 'player_type', 'txn_id']
