from django import forms
from .models import Gig, Proposal


class GigForm(forms.ModelForm):

    class Meta:
        model = Gig

        fields = [
            'title',
            'category',
            'description',
            'price',
        ]

class ProposalForm(forms.ModelForm):

    class Meta:

        model = Proposal

        fields = [
            'message'
        ]