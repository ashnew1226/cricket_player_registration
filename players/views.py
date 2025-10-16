from django.shortcuts import render, redirect
from .forms import PlayerForm
from .models import Player

def register_player(request):
    if request.method == 'POST':
        form = PlayerForm(request.POST, request.FILES)
        if form.is_valid():
            player = form.save(commit=False)
            player.payment_status = 'Pending'  # default
            player.save()
            return render(request, 'players/success.html', {
                'message': '✅ Registration submitted! We will verify your payment.',
                'player': player
            })
    else:
        form = PlayerForm()

    # Pass the QR code URL to template
    qr_url = '/static/players/upi_qr.png'  # Place your QR image here in static folder
    return render(request, 'players/register.html', {'form': form, 'qr_url': qr_url})
