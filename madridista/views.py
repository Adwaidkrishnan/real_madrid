from django.shortcuts import render
from django.views import View
from django.http import JsonResponse
from madridista.models import Football
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from json import loads
@method_decorator(csrf_exempt,name="dispatch")
class TeamListCreateView(View):
    def get(self,request,*args,**kwargs):
        qs=list(Football.objects.values())
        #result=[{"name":Football.name,"ranking":Football.ranking,"home_ground":Football.home_ground,"league":Football.league} for football in qs]
        return JsonResponse({"data":qs,"status":"200ok"})
    
    def post(self,request,*args,**kwargs):
        data=loads(request.body)
        Football.objects.create(
            name=data.get("name"),
            ranking=data.get("ranking"),
            home_ground=data.get("home_ground"),
            league=data.get("league")        
            )
        return JsonResponse({"message":"created"})
    
@method_decorator(csrf_exempt,name="dispatch")
class TeamRetrieveUpdateDeleteView(View):
    def get(self,request,*args,**kwargs):
        id=kwargs.get("pk")
        qs=Football.objects.get(id=id)
        result={
            "id":qs.id,
            "name":qs.name,
            "ranking":qs.ranking,
            "home_ground":qs.home_ground,
            "league":qs.league
        }

        return JsonResponse({"data":result})
    
    def delete(self,request,*args,**kwargs):
        id=kwargs.get("pk")
        Football.objects.get(id=id).delete()
        return JsonResponse({"message":"deleted","status":"200ok"})
    
    def put(self,request,*args,**kwargs):
        id=kwargs.get("pk")
        data=loads(request.body)
        Football.objects.filter(id=id).update(**data)
        return JsonResponse({"message":"updated","status":"200ok"})


        


