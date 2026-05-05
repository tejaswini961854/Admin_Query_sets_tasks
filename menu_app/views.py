from django.shortcuts import render
from .models import MenuItem

def menu_board(request):
    full_menu = MenuItem.objects.all().order_by('price')
    
    non_veg_items = MenuItem.objects.filter(is_veg=False)
    
    signature_biryani = MenuItem.objects.get(name="Hyderabadi Chicken Biryani")
    
    context = {
        'full_menu': full_menu,
        'non_veg_items': non_veg_items,
        'signature_biryani': signature_biryani,
    }
    
    return render(request, 'menu_app/menu_board.html', context)
