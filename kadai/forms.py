from django import forms
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'date', 'location', 'memo']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'memo': forms.Textarea(attrs={'rows':3}),
        }


from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="お名前")
    email = forms.EmailField(label="メールアドレス")
    message = forms.CharField(widget=forms.Textarea, label="内容")

from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="お名前")
    email = forms.EmailField(label="メールアドレス")
    message = forms.CharField(widget=forms.Textarea, label="お問い合わせ内容")
