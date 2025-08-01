from django.shortcuts import render, redirect
from django.contrib import messages
from merch.models import MerchOrder

def merch_page(request):
    return render(request, 'merch/merch.html')

def process_order(request):
    if request.method == 'POST':
        merch_name = request.POST.get('merchName')
        merch_price = int(request.POST.get('merchPrice'))
        buyer_name = request.POST.get('buyerName')
        buyer_npm = request.POST.get('buyerNpm')
        faculty = request.POST.get('faculty')
        quantity = int(request.POST.get('quantity'))
        
        order = MerchOrder.objects.create(
            buyer_name=buyer_name,
            buyer_npm=buyer_npm,
            faculty=faculty,
            merch_name=merch_name,
            price=merch_price,
            quantity=quantity
        )
        
        messages.success(
            request, 
            f'Pembelian berhasil! Terima kasih telah memesan {merch_name} sebanyak {quantity} item.'
        )
        
        return redirect('merch:merch_page')
    
    return redirect('merch:merch_page')