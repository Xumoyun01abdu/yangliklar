from django import forms

from .models import News


class CommentForm(forms.Form):
    comment = forms.CharField(widget=forms.TextInput(
        attrs={
            "style": "width: 50%;",
            "placeholder": "Enter your comment",
        }
    ), max_length=5, label="Koment")
    # news = forms.ModelChoiceField(queryset=News.objects.filter(published=True))