# this is a python file created by me --piyush  
from django.http import HttpResponse 
from django.shortcuts import render
  

def index(request):
    
    return render(request,'index.html')

def ex1(request):
    s='''<a href="https://www.youtube.com/watch?v=lcpqpxVowU0">codewithharry</a>'''
    return HttpResponse(s)
 
def analyze(request):
    #get the text 
    dftext=request.POST.get('text','default')
    #check check box values
    removepunc=request.POST.get('removepunc','off')
    fullcaps=request.POST.get('fullcaps','off')
    newlineremover=request.POST.get('newlineremover',"off")
    extraspaceremover=request.POST.get('extraspaceremover',"off")
    charactercounter=request.POST.get('charactercounter',"off")
   
   #check which checkbox is onn 
    if removepunc=="on":    
        punctutations='''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        analyzed=""
        for char in dftext:
            if char not in punctutations:
                analyzed=analyzed+char
        params={'purpose':'remove punctutations','analyzed_text':analyzed}
        dftext=analyzed
        # return render(request,"analyze.html",params) 
    if (fullcaps=="on"):
        analyzed=""
        for char in dftext:
            analyzed=analyzed + char.upper()
        params={'purpose':'changed to uppercase','analyzed_text':analyzed}
        dftext=analyzed

        # return render(request,"analyze.html",params)
    if (newlineremover=="on"):
        analyzed=""
        for char in dftext:
            if char!="\n" and char!="\r":
                analyzed=analyzed + char
        params={'purpose':'remove new lines','analyzed_text':analyzed}
        dftext=analyzed
        # return render(request,"analyze.html",params)

        
    if (extraspaceremover=="on"):
        analyzed=""
        for index, char  in enumerate(dftext):

            if index == len(dftext)-1:
                analyzed = analyzed + char

            
            elif not( dftext[index]==" "and dftext[index+1]==" "):
                analyzed=analyzed + char
        params={'purpose':' new lines removed','analyzed_text':analyzed}
        dftext=analyzed
        # return render(request,"analyze.html",params)
    
    # if (charactercounter=="on"):
    #     analyzed=""
    #     count=0
    #     for char in dftext:
    #         count+=1
            
    #     params={'purpose':'the number of characters are ','analyzed_text':analyzed }
    if(removepunc!="on" and fullcaps!="on" and newlineremover!="on" and extraspaceremover!="on"):
        return HttpResponse("please select any opertion and try again ")

    return render(request,"analyze.html",params)
    
    









