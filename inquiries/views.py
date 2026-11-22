from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from properties.models import Property
from .forms import PropertyRequestForm
from .models import PropertyRequest

@login_required
def request_create_view(request, pk):

    property = get_object_or_404(Property, pk=pk)

    if request.user.role != 'customer':
        messages.error(request, 'فقط مشتری می‌تواند درخواست بازدید ثبت کند.')
        return redirect('property_detail', pk=property.pk)

    if request.method == 'POST':
        form = PropertyRequestForm(request.POST)

        if form.is_valid():
            property_request = form.save(commit=False)
            property_request.user = request.user
            property_request.property = property
            property_request.save()

            messages.success(request, 'درخواست بازدید با موفقیت ثبت شد.')

            return redirect('property_detail', pk=property.pk)

    else:
        form = PropertyRequestForm()

    return render(
        request,
        'inquiries/request_form.html',
        {
            'form': form,
            'property': property
        }
    )

@login_required
def request_list_view(request):

    if request.user.role != 'agent':
        messages.error(request, 'فقط مشاور املاک اجازه مشاهده درخواست‌ها را دارد.')
        return redirect('home')

    requests = PropertyRequest.objects.filter(
        property__owner=request.user
    ).order_by('-id')

    return render(
        request,
        'inquiries/request_list.html',
        {'requests': requests}
    )

@login_required
def request_status_update_view(request, pk, status):

    if request.user.role != 'agent':
        messages.error(request, 'فقط مشاور می‌تواند وضعیت درخواست را تغییر دهد.')
        return redirect('home')

    property_request = get_object_or_404(
        PropertyRequest,
        pk=pk,
        property__owner=request.user
    )

    if request.method != 'POST':
        return redirect('request_list')

    if status not in ['approved', 'rejected']:
        return redirect('request_list')

    property_request.status = status
    property_request.save()

    if status == 'approved':
        messages.success(request, 'درخواست بازدید تأیید شد.')
    else:
        messages.success(request, 'درخواست بازدید رد شد.')

    return redirect('request_list')

@login_required
def my_requests_view(request):
    requests = PropertyRequest.objects.filter(
        user=request.user
    ).order_by('-id')

    return render(
        request,
        'inquiries/my_requests.html',
        {'requests': requests}
    )