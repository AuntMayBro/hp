from django import forms
from .models import Post, Category
from django.core.exceptions import ValidationError

class BlogPostForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label="--- Select an existing category ---",
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="Category"
    )
    new_category = forms.CharField(
        max_length=100,
        required=False,
        label="Or create a new category",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Pediatrics'})
    )

    class Meta:
        model = Post
        fields = ['title', 'image', 'category', 'new_category', 'summary', 'content', 'is_draft']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter post title'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'summary': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'A short, catchy summary'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10, 'placeholder': 'The full content of the post'}),
            'is_draft': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get('category')
        new_category = cleaned_data.get('new_category')

        if not category and not new_category:
            raise ValidationError("You must either select an existing category or provide a new one.", code='category_required')

        if category and new_category:
            raise ValidationError("Please select an existing category OR provide a new one, not both.", code='category_ambiguous')
        
        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        new_category_name = self.cleaned_data.get('new_category', '').strip()
        
        if new_category_name:
            category_obj, created = Category.objects.get_or_create(
                name__iexact=new_category_name, 
                defaults={'name': new_category_name}
            )
            instance.category = category_obj
        else:
            instance.category = self.cleaned_data['category']

        if commit:
            instance.save()
            
        return instance
    