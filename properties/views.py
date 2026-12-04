
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import PropertyForm
from .models import Property

import logging

logger = logging.getLogger(__name__)


@login_required
def property_create_view(request):

    if request.user.role != 'agent':
        messages.error(request, 'فقط مشاور املاک می‌تواند ملک ثبت کند.')
        logger.warning(
            "Unauthorized property creation attempt by user ID=%s",
            request.user.id
        )
        return redirect('home')

    if request.method == 'POST':
        form = PropertyForm(request.POST)

        if form.is_valid():
            property = form.save(commit=False)
            property.owner = request.user
            property.save()
            form.save_m2m()

            logger.info(
                "Property created: ID=%s by user ID=%s",
                property.id,
                request.user.id
            )

            messages.success(request, 'ملک با موفقیت ثبت شد.')
            return redirect('home')

    else:
        form = PropertyForm()

    return render(
        request,
        'properties/property_form.html',
        {'form': form}
    )


def property_list_view(request):

    filters = request.GET

    if filters:
        request.session['last_search'] = filters.dict()

    saved_filters = request.session.get('last_search', {})

    properties = Property.objects.with_filters(
        filters if filters else saved_filters
    ).order_by('-id')

    response = render(
        request,
        'properties/property_list.html',
        {
            'properties': properties,
            'last_city': request.COOKIES.get('last_city', '')
        }
    )

    if filters.get('city'):
        response.set_cookie(
            'last_city',
            filters.get('city'),
            max_age=60 * 60 * 24 * 30
        )

    return response


def property_detail_view(request, pk):

    property = get_object_or_404(Property, pk=pk)

    return render(
        request,
        'properties/property_detail.html',
        {'property': property}
    )


@login_required
def property_edit_view(request, pk):

    if request.user.role != 'agent':
        messages.error(request, 'فقط مشاور املاک اجازه ویرایش ملک را دارد.')
        logger.warning(
            "Unauthorized property edit attempt by user ID=%s",
            request.user.id
        )
        return redirect('home')

    property = get_object_or_404(
        Property,
        pk=pk,
        owner=request.user
    )

    if request.method == 'POST':
        form = PropertyForm(request.POST, instance=property)

        if form.is_valid():
            form.save()

            logger.info(
                "Property updated: ID=%s by user ID=%s",
                property.id,
                request.user.id
            )

            messages.success(request, 'ملک با موفقیت ویرایش شد.')
            return redirect('property_list')

    else:
        form = PropertyForm(instance=property)

    return render(
        request,
        'properties/property_form.html',
        {'form': form}
    )


@login_required
def property_delete_view(request, pk):

    if request.user.role != 'agent':
        messages.error(request, 'فقط مشاور املاک اجازه حذف ملک را دارد.')
        logger.warning(
            "Unauthorized property deletion attempt by user ID=%s",
            request.user.id
        )
        return redirect('home')

    property = get_object_or_404(
        Property,
        pk=pk,
        owner=request.user
    )

    if request.method == 'POST':

        logger.info(
            "Property deleted: ID=%s by user ID=%s",
            property.id,
            request.user.id
        )

        property.delete()
        messages.success(request, 'ملک با موفقیت حذف شد.')
        return redirect('property_list')

    return render(
        request,
        'properties/property_confirm_delete.html',
        {'property': property}
    )
