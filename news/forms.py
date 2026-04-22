from django import forms
from ckeditor_uploader.widgets import CKEditorUploadingWidget   
from .models import News

class NewsForm(forms.ModelForm):
    content = forms.CharField(widget=CKEditorUploadingWidget())
    class Meta:
        model = News
        fields = ['title', 'content']
        
        