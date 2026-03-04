from django import forms
from .models import Note


# form to create and edit notes
class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'content']
