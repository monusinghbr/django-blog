from django.http import HttpResponse

def home(request):
  return HttpResponse("<h1>Welcome to aur Django Project: Home page</h1>")

