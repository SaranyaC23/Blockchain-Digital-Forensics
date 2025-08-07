from django.shortcuts import render,redirect,get_object_or_404
from .models import WhatWeDo, PricingPlan, Resource
from .forms import WhatWeDoForm, OfferingItemForm
from django.contrib import messages
from .models import OfferingType, OfferingItem


def home_view(request):
    what_we_do = WhatWeDo.objects.all()
    offerings = OfferingItem.objects.all()
    pricing_plans = PricingPlan.objects.prefetch_related('features').all()
    resources = Resource.objects.filter(is_deleted=False, published=True)[:6]  # Show latest 6 featured

    context = {
        'what_we_do': what_we_do,
        'offerings': offerings,
        'pricing_plans': pricing_plans,
        'resources': resources,
    }
    return render(request, 'home.html', context)


def what_we_do_view(request):
    items = WhatWeDo.objects.all()
    return render(request, 'whatwedo.html', {'items': items})

def what_we_do_detail_view(request, pk):
    item = get_object_or_404(WhatWeDo, pk=pk)
    return render(request, 'whatwedo_detail.html', {'item': item})


def offering_list_view(request):
    types = OfferingType.objects.all()
    return render(request, 'offering/list_types.html', {'types': types})

def offering_items_view(request, type_id):
    offer_type = get_object_or_404(OfferingType, id=type_id)
    items = offer_type.items.all()
    return render(request, 'offering/items.html', {'type': offer_type, 'items': items})

def offering_create_view(request, type_id):
    offer_type = get_object_or_404(OfferingType, id=type_id)
    form = OfferingItemForm(request.POST or None)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.type = offer_type
        obj.save()
        messages.success(request, 'Offering created successfully.')
        return redirect('offering_items', type_id=type_id)
    return render(request, 'offering/form.html', {'form': form, 'type': offer_type})

def offering_update_view(request, id):
    item = get_object_or_404(OfferingItem, id=id)
    form = OfferingItemForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        messages.success(request, 'Updated successfully.')
        return redirect('offering_items', type_id=item.type.id)
    return render(request, 'offering/form.html', {'form': form, 'type': item.type})

def offering_delete_view(request, id):
    item = get_object_or_404(OfferingItem, id=id)
    type_id = item.type.id
    item.delete()
    messages.success(request, 'Deleted successfully.')
    return redirect('offering_items', type_id=type_id)


