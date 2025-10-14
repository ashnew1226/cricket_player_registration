import razorpay
from django.conf import settings
from django.shortcuts import render, redirect
from .forms import PlayerForm
from .models import Player
from django.views.decorators.csrf import csrf_exempt
def register_player(request):
    if request.method == 'POST':
        form = PlayerForm(request.POST, request.FILES)
        if form.is_valid():
            player = form.save(commit=False)

            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
            payment = client.order.create({
                'amount': 100 * 100,  # 100 INR (in paise)
                'currency': 'INR',
                'payment_capture': '1'
            })

            player.razorpay_order_id = payment['id']
            player.save()

            return render(request, 'players/payment.html', {
                'form': form,
                'payment': payment,
                'player': player,
                'razorpay_key': settings.RAZORPAY_KEY_ID
            })
    else:
        form = PlayerForm()
    return render(request, 'players/register.html', {'form': form})
@csrf_exempt
def payment_success(request):
    if request.method == "POST":
        data = request.POST
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        try:
            client.utility.verify_payment_signature({
                'razorpay_order_id': data['razorpay_order_id'],
                'razorpay_payment_id': data['razorpay_payment_id'],
                'razorpay_signature': data['razorpay_signature']
            })
            player = Player.objects.get(razorpay_order_id=data['razorpay_order_id'])
            player.razorpay_payment_id = data['razorpay_payment_id']
            player.razorpay_signature = data['razorpay_signature']
            player.save()
            return render(request, 'players/success.html', {'player': player})
        except:
            return render(request, 'players/failure.html')