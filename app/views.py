"""
Definition of views.
"""

from datetime import datetime
from django.shortcuts import render
from django.http import HttpRequest

def home(request):
    """Renders the home page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/index.html',
        {
            'title':'Home Page',
            'year':datetime.now().year,
        }
    )

def contact(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/contact.html',
        {
            'title':'Contact',
            'message':'Your contact page.',
            'year':datetime.now().year,
        }
    )

def about(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/about.html',
        {
            'title':'About',
            'message':'Your application description page.',
            'year':datetime.now().year,
        }
    )

from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa

def generate_pdf(request):
    if request.method == 'POST':
        text = request.POST.get('text', '')
        
        # specific template for PDF or just simple HTML
        template_path = 'app/pdf_template.html'
        context = {'text': text}
        
        # Create a Django response object, and specify content_type as pdf
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="transcript.pdf"'
        
        # We can also just generate simple HTML string if we don't want another template file
        # But a template is better for styling. 
        # Let's create a temporary template string or use a new file.
        # For robustness, I'll assume we'll create `app/templates/app/pdf_template.html`.
        
        template = get_template(template_path)
        html = template.render(context)
        
        # create a pdf
        pisa_status = pisa.CreatePDF(
           html, dest=response)

        # if error then show some funy view
        if pisa_status.err:
           return HttpResponse('We had some errors <pre>' + html + '</pre>')
        return response
    return HttpResponse("Invalid request", status=400)
