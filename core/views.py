from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from marketplace.models import Gig, Proposal


def home(request):
    return render(request, 'home.html')

@login_required
def freelancer_dashboard(request):

    if request.user.role != 'freelancer':
        return HttpResponseForbidden(
            "Access Denied"
        )
    gigs = Gig.objects.filter(
        owner=request.user
    )
    total_gigs = gigs.count()

    proposals = Proposal.objects.filter(
        gig__owner = request.user
    ).order_by('-created_at')
    context = {
        'gigs': gigs,
        'total_gigs': total_gigs,
        'proposals': proposals,
    }
    return render(
        request,
        'freelancer_dashboard.html',
        context
    )

@login_required
def client_dashboard(request):

    if request.user.role != 'client':
        return HttpResponseForbidden(
            "Access Denied"
        )
    proposals = Proposal.objects.filter(
        sender=request.user
    ).order_by('-created_at')

    total_proposals = proposals.count()
    context = {
        'proposals': proposals,
        'total_proposals': total_proposals,
    }
    return render(
        request,
        'client_dashboard.html',
        context
    )

@login_required
def recruiter_dashboard(request):
    if request.user.role != 'recruiter':
        return HttpResponseForbidden(
            "Access Denied"
        )
    return render(request, 'recruiter_dashboard.html')

@login_required
def supplier_dashboard(request):

    if request.user.role != 'supplier':
        return HttpResponseForbidden(
            "Access Denied"
        )
    return render(request, 'supplier_dashboard.html')
