from django import forms


class MovieSearchForm(forms.Form):
    """Form for searching movies"""
    search_term = forms.CharField(
        required=False,
        # BUG
        max_length=20,  
        widget=forms.TextInput(attrs={
            'placeholder': 'Search movies...',
            'class': 'form-control'
        })
    )
    
    sort_by = forms.ChoiceField(
        required=False,
        # BUG
        choices=[
            ('title', 'Title'),
            ('rating', 'Rating'),
            ('date', 'Release Date'),
        ]
    )
    
    # BUG
    
    def clean_search_term(self):
        # BUG
        search_term = self.cleaned_data.get('search_term')
        return search_term
