from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

from bboard.models import Bb

def index(request):
    #template =  loader.get_template('index.html')
    bbs = Bb.objects.all()
    context = {'bbs': bbs}

    #return HttpResponse(template.render(context, request))
    return render(request, 'index.html', context)



    #s = 'Список Объявлений\r\n\r\n\r\n'

    #for bb in Bb.objects.all():
        #s += bb.title + '\r\n\r\n' + bb.content +'\r\n\r\n'


    #return HttpResponse(s, content_type='text/plain; charset=utf-8') # для Html странички
