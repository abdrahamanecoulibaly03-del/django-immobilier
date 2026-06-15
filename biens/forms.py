from django import forms
from .models import Bien, Category, Tag
class UploadFileForm(forms.Form):
    file = forms.FileField(label="Файл")
class BienModelForm(forms.ModelForm):
    class Meta:
        model = Bien
        fields = ['title', 'slug', 'content', 'is_published', 'category', 'tags', 'photo','address', 'latitude', 'longitude']

    # Personnalisation des champs de type ModelChoiceField
    category = forms.ModelChoiceField(queryset=Category.objects.all(), empty_label="Choisissez une catégorie", label="Catégorie")
    tags = forms.ModelMultipleChoiceField(queryset=Tag.objects.all(), required=False, label="Tags", widget=forms.CheckboxSelectMultiple)

    # Validateur personnalisé pour le titre
    def clean_title(self):
        title = self.cleaned_data['title']
        if len(title) > 50:
            raise forms.ValidationError("Le titre ne doit pas dépasser 50 caractères.")
        return title