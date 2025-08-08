from django.shortcuts import render

def homepage(request):
    context={
        'name':'Sahithi',
        'stud_id':'23RH1A67Q7',
        'mail_id':'sdss121105@gmail.com',
        'college':'MRECW',
        'phone_no':9989333256

    }
    return render(request, 'index.html',context)

def aboutUs(request):
    return render(request, 'about.html')

def servicePage(request):
    return render(request, 'service.html')

def contactUs(request):
    return render(request, 'contact.html')

#write logic for addition of two number
def addition(request):
    if request.method == 'GET':
        var1 = int(request.GET['fvalue1'])
        var2 = int(request.GET['fvalue2'])
        result = var1+var2
    return render(request, 'result.html',{'addresult':result})
