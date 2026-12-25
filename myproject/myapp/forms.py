from django import forms
from .models import Customer, Emp, Blogpost

class InputForm1(forms.Form):
    name = forms.CharField()
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())


class InputForm2(forms.Form):
    name = forms.CharField()
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())
    age= forms.IntegerField()
    dob = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    gender = forms.ChoiceField(choices=[('M', 'Male'), ('F', 'Female')])
    address = forms.CharField(widget=forms.Textarea)
    profile_picture = forms.ImageField()


class EmpForm(forms.ModelForm):
    class Meta:
        model = Emp
        fields = '__all__'


class BlogpostForm(forms.ModelForm):
    class Meta:
        model = Blogpost
        fields = "__all__"

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [ 'phone', 'address']




class inputForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())



from django import forms
from .models import Feedback

class FeedbackForm (forms.ModelForm):
    class Meta:
        model = Feedback
        fields = '__all__'

    def clean_comments(self):
        comments = self.cleaned_data['comments']
        if len(comments)<10:
            raise forms.ValidationError(
                "Comments must be more then 10 character"
            )
        return  comments
    