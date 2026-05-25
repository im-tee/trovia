from django.urls import path
from .views import (
create_gig,
marketplace_feed,
gig_detail,
inbox,
send_message
)

urlpatterns = [

    path(
        'create-gig/',
        create_gig,
        name='create_gig'
    ),

    path(
        '',
        marketplace_feed,
        name='marketplace_feed'
    ),

    path(
        'gig/<int:gig_id>/',
        gig_detail,
        name='gig_detail'
    ),

    path(
        'inbox/',
        inbox,
        name='inbox'
    ),

    path(
        'message/<int:user_id>/',
        send_message,
        name='send_message'
    ),

]