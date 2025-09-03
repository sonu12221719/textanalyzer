from django.shortcuts import render,HttpResponse

# Create your views here.
def index(request):
    return render(request, 'myapp/index.html')

def analyze(request):
    value = ""
    punctuations = "!()-[]{};:'\"\\,<>./?@#$%^&*_~"
    countVal = 0

    if request.method == "POST":
        value = request.POST.get('paragraph', '')

        if request.POST.get('removepunc'):
            new_val = ""
            for ch in value:
                if ch not in punctuations:
                    new_val += ch
            value = new_val   # update value

        if request.POST.get('uppercase'):
            value = value.upper()

        if request.POST.get('removeNewLine'):
            new_val = ""
            for ch in value:
                if ch != '\n':
                    new_val += ch
            value = new_val

        if request.POST.get('charcount'):
            for ch in value:
                if ch != ' ':
                    countVal += 1
            return HttpResponse(f"Count of characters: {countVal}")

    return HttpResponse(f"Input value is: {value}")
