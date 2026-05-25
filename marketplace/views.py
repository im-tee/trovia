from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import GigForm, ProposalForm
from .models import Gig, Proposal, Message
from users.models import User


@login_required
def create_gig(request):

    if request.user.role != 'freelancer':
        return redirect('/')

    if request.method == 'POST':

        form = GigForm(request.POST)

        if form.is_valid():

            gig = form.save(commit=False)

            gig.owner = request.user

            gig.save()

            return redirect('/dashboard/freelancer/')

    else:

        form = GigForm()

    return render(
        request,
        'create_gig.html',
        {'form': form}
    )

def marketplace_feed(request):
    gigs = Gig.objects.all().order_by(
        '-created_at'
    )

    context = {
        'gigs': gigs
    }

    return render(
        request,
        'marketplace_feed.html',
        context
    )
def gig_detail(request, gig_id):

    gig = Gig.objects.get(id=gig_id)

    if request.method == 'POST':

        if request.user.is_authenticated:

            form = ProposalForm(request.POST)

            if form.is_valid():
                proposal = form.save(commit=False)

                proposal.gig = gig
                proposal.sender = request.user

                proposal.save()

        return redirect(
            f'marketplace/gig/{gig_id}/'
        )
    else:
        form = ProposalForm()

    context = {
        'gig': gig
    }

    return render(
        request,
        'gig_detail.html',
        context
    )

@login_required
def inbox(request):

    received_messages = Message.objects.filter(
        reciever = request.user
    ).order_by('-timestamp')

    sent_messages = Message.objects.filter(
        sender = request.user
    ).order_by('-timestamp')

    context = {
        'recieved_messages': received_messages,
        'sent_messages': sent_messages,
    }

    return render(
        request,
        'inbox.html',
        context
    )

@login_required
def send_message(request):

    reciever = User.objects.get(id=user_id)

    if request.method == 'POST':

        content = request.POST.get('content')

        Message.objects.create(
            sender=request.user,
            receiver=reciever,
            content=content
        )

        return redirect('/marketplace/inbox/')
    context = {
        'reciever': reciever
    }

    return render(
        request,
        'send_message.html',
        context
    )