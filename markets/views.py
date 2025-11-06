from django.shortcuts import render

def watchlist(request):
    return render(request, 'watchlist.html')

def portfolio(request):
    return render(request, 'portfolio.html')

def targets(request):
    return render(request, 'targets.html')

def vwap_live(request):
    return render(request, 'vwap_live.html')
