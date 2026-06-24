from django import forms
from .models import Package,Category,Photo,Blog,Days
from django.forms import inlineformset_factory

class PackageForm(forms.ModelForm):
    class Meta:
        model = Package
        exclude = ['add_to_home','features']
  

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        exclude = ['add_to_home','image']
        widgets = {
            'add_to_dmc': forms.CheckboxInput(attrs={'id': 'dmc_checkbox', 'onchange': 'toggleReorder()'}),
            'reorder': forms.NumberInput(attrs={'id': 'reorder_field'}),
        }

class PhotoForm(forms.ModelForm):

    class Meta:
        model = Photo
        fields = ['image','name']
        
    
    # today added code 21-04-2026    
class DayForm(forms.ModelForm):
    class Meta:
        model = Days
        exclude = ['package']
        
DayFormSet = inlineformset_factory(
    Package, # parent
    Days, # child
    form=DayForm, 
    extra =0,
    can_delete=True

)