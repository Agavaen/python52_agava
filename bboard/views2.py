import requests
from django.http import HttpResponse

def get_todos(request):

    todos = requests.get("https://jsonplaceholder.typicode.com/todos/").json()


    print(todos[:5])


    text = ""
    for t in todos[:10]:
        text += f"{t['id']}: {t['title']}<br>"

    return HttpResponse(text)