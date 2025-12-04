from django.http import HttpResponse,JsonResponse

def home_page(request):
    print("Home Page Requested")
    list=['Kaushal','Bikram']
    return JsonResponse(list,safe=False)
   