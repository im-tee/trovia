from django.urls import path

from .views import (
    home,
    freelancer_dashboard,
    client_dashboard,
    recruiter_dashboard,
    supplier_dashboard
)

urlpatterns = [

    path('', home, name='home'),

    path(
        'dashboard/freelancer/',
        freelancer_dashboard,
        name='freelancer_dashboard'
    ),

    path(
        'dashboard/client/',
        client_dashboard,
        name='client_dashboard'
    ),

    path(
        'dashboard/recruiter/',
        recruiter_dashboard,
        name='recruiter_dashboard'
    ),

    path(
        'dashboard/supplier/',
        supplier_dashboard,
        name='supplier_dashboard'
    ),
]