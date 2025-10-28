from django.shortcuts import render, redirect
from django.http import JsonResponse
# from django.contrib.auth.models import User
from django.contrib.auth import authenticate , login , logout
import re , json
from .models import Todolist
from django.utils import timezone
from ToDoApp.function import validate_email , validate_pass, validate_username, firstAndLastName, LastName
from ToDoApp.models import CustomUser




def signupview(request):
    if request.method == 'POST':
        
        if not request.body.strip():
            return JsonResponse({"Error": "Enter The User Informations"}, status= 400)
        
        data = json.loads(request.body)
        
        username = data.get('username')
        password = data.get('password')
        conf_password = data.get('Confirm_password')
        email = data.get('email')
        first_name = data.get('first_name')
        last_name = data.get('last_name')
        
        if conf_password is None:
            return JsonResponse({"Message": "Confirm Password is manadtory"}, status =400)
        
        if password != conf_password:
            return JsonResponse({"Error": "Password and confirm_password both must be same"}, status = 400)
    
        if  username and  password and email and first_name and conf_password:
                if  CustomUser.objects.filter(username=username).exists():
                    return JsonResponse({"Error" : "Username already exist, try another username"} , status = 409)
                
                
                if not validate_pass(password):
                    return JsonResponse({"Error" : "Password is mandtory and Password must contain atleast a Uppercase, a lowercase , a special charcter and a number and minimum length must be 6"}, status= 400) 
                if not validate_username(username):
                    return JsonResponse({"Error": "User name is mandatory and User must contain only lowercase characters"}, status= 400) 
                if not validate_email(email):
                    return JsonResponse({"Error": "Email is manadtory and Enter a valid Email"}, status = 400)
                if not firstAndLastName(first_name):
                    return JsonResponse({"Error": "First name is mandatory and First name must contain only alphabetical"}, status = 400)
                if not LastName(last_name):
                    return JsonResponse({"Error":"Last name must contain only alphabetical"}, status = 400)
                else:
                    user= CustomUser.objects.create_user(
                        username = username,
                        password = password,
                        email = email,
                        first_name = first_name,
                        last_name = last_name
                    )
                    return JsonResponse({"message" :"User Registerd Successfully",
                                        "username": username,
                                        "email" : email,
                                        "first name": first_name,
                                        "last name" :last_name
                                            }, status = 201)    
                    
        else:
                return JsonResponse({"Error": "Enter all required field"}, status=400)
    else :
       
        return JsonResponse({"error" :"method not allowed"}, status = 405)
    
    
    
    

# def loginview(request):
#     if request.method == 'POST':
#         if  not request.body.strip():
#                 return JsonResponse({"Error": "Enter The Username and password"}, status= 400)
            
#         data = json.loads(request.body)
#         username = data.get('username')
#         password = data.get('password')
         
#         if not username or not password:
#                 return JsonResponse({"Error": "username and password both mandatory"}, status=400)
        
#         user = authenticate(request=request, username=username, password=password)
       
#         if user is not None :
#             login(request, user)
#             return JsonResponse({"message": "User logged in successfully" }, status = 200)
#         else:
#             return JsonResponse({"message": "User or Password is incorrect"}, status = 401)
        
        
def loginview(request):
    if request.method == 'POST':
        if  not request.body.strip():
                return JsonResponse({"Error": "Enter The email and password"}, status= 400)
            
        data = json.loads(request.body)
        email = data.get('email')
        password = data.get('password')
         
        if not email or not password:
                return JsonResponse({"Error": "email and password both mandatory"}, status=400)
        
        user = authenticate(request=request, email= email, password=password)
       
        if user is not None:
            login(request, user)
            return JsonResponse({"message": "User logged in successfully" }, status = 200)
        else:
            return JsonResponse({"message": "User or Password is incorrect"}, status = 401)        


def logoutview(request):
    if request.user.is_authenticated:
        logout(request)
        return JsonResponse({"message" :"you are successfully logout"}, status = 200)
    else:
        return JsonResponse({"Error" :"User is not login"}, status = 400)
    
    
    
    
def createtask(request):
     if request.method == 'POST':
          if not request.body.strip():
            return JsonResponse({"Error": "Enter the task"}, status= 400)
        
          data = json.loads(request.body)
          
          title = data.get('title')
          print(request.user)
          description = data.get('description')
          if request.user.is_authenticated:
            if title and description  :
                todo= Todolist.objects.create(
                            title= title,
                            description  = description ,
                            user_id = request.user.id
                        )
                todo.save()
                return JsonResponse({"message": "Task added successfully"}, status =201)
            else :
                return JsonResponse({"Error": "Enter title and description"}, status = 400)
          else:
             return JsonResponse({"Error": "user is not loged in"}, status = 400)
             
            
     else:
          return JsonResponse({"error" :"method not allowed"}, status = 405)
    




def readtask(request):
    if request.method == 'GET':
     if request.user.is_authenticated:
         x =Todolist.objects.filter(active =True, user_id = request.user.id).values("title", "description", "create_date")  
         return JsonResponse({"Details": list(x)})
     else:
         return JsonResponse({"Error": "You are not Login"}, status =400)
    else :
       return JsonResponse({"error" :"method not allowed"}, status = 405)
    
         
    


def updatetask(request):
      if request.method == 'PUT':
          if not request.body.strip():
            return JsonResponse({"Error": "Enter The User Informations"}, status= 400)
        
          data = json.loads(request.body)
          
          updateid = data.get('id')
          updateTitle= data.get('updateTitle')
          updatedis = data.get('updatedis')
          
        #   x= Todolist.objects.filter(title=title).values('id')
        #   print(x)
        
          
          if request.user.is_authenticated :
                if updateid is not None and updateTitle is not None and updatedis is None:
                 Todolist.objects.filter(id=updateid).update(title=updateTitle, up_date = timezone.now())
                 return JsonResponse({"Message": "Titile Updated successfully"}, status = 200)

             
             
                if updateid is not None and updatedis is not None and updateTitle is None:
                      Todolist.objects.filter(id =updateid).update(description = updatedis, up_date = timezone.now())
                      return JsonResponse({"Message": "description Updated successfully"}, status = 200)
                  
                if updateid is not None and updateTitle is not None and updatedis is not None:
                    Todolist.objects.filter(id = updateid).update(title = updateTitle, description= updatedis, up_date = timezone.now())
                    return JsonResponse({"Message": "title and ddescription Updated successfully"}, status = 200)
                if updateid is not None and updateTitle is None and updatedis is None:
                    return JsonResponse({"Message":"Enter title or description which you want to update"})
                    
                else :
                     return JsonResponse({"Error": "task was not found"}, status = 400)
                    
            
          else:
                return JsonResponse({"Error": "You are not Login"}, status = 400)

      else:
          return JsonResponse({"error" :"method not allowed"}, status = 405)
    

              
              
def deletetask(request):
      if request.method == 'DELETE':
          if not request.body.strip():
            return JsonResponse({"Error": "Enter The task which you want to delete"}, status= 400)
          
        
         
          data = json.loads(request.body)
          
          delid = data.get('id')
          
          if request.user.is_authenticated :
              
             if not delid :
                return JsonResponse({"Message": "id required"}, status = 400)
              
             if Todolist.objects.filter(id = delid , active = True):
             
              Todolist.objects.filter(id = delid).update(active= False, del_date = timezone.now())
             
              return JsonResponse({"Message": "User deleted successfully"})   
          
             else:  
              return JsonResponse({"Error": "invalid delid"} , status = 400)
          else:  
              return JsonResponse({"Error": "You are not Login"} , status = 400)
          
      else:
          return JsonResponse({"error" :"method not allowed"}, status = 405)
      
      
      
def markToDone(request):
    if request.method == 'POST':
         if not request.body.strip():
            return JsonResponse({"Error": "Enter The id which you want to mark as done"}, status= 400)
        
         data = json.loads(request.body)
         
         markid = data.get('id')
         
         if request.user.is_authenticated:
             
             if not markid :
                 return JsonResponse({"Message": "id required"}, status = 400)
            
             if Todolist.objects.filter(id = markid , markToDone = False):
             
               Todolist.objects.filter(id = markid).update(markToDone= True)
             
               return JsonResponse({"Message": "Task has been completed"}, status = 200)
            
             if Todolist.objects.filter(id = markid, markToDone = True):
                 return JsonResponse({"Message": "Task has been completed alreaady"}, status = 409)
                 
             else:  
              return JsonResponse({"Error": "invalid id"} , status = 400)
         else:  
              return JsonResponse({"Error": "You are not Login"} , status = 400)
    else:
          return JsonResponse({"error" :"method not allowed"}, status = 405)
      
      
      
      
def readTaskStatus(request):
    if request.method == 'GET':
        
     if not request.body.strip():
            return JsonResponse({"Error": "Enter Status for Details"}, status= 400)
        
     data = json.loads(request.body)
         
     status = data.get('status')
     
     
         
        
     if request.user.is_authenticated:
         x =Todolist.objects.filter(markToDone =True, user_id = request.user.id).values("title", "description")  
         y =Todolist.objects.filter(markToDone =False, user_id = request.user.id).values("title", "description")  
         if status == "marked":
              return JsonResponse({"Marked task": list(x)})
         if status == "unmarked":
             return JsonResponse({"Unmarked task": list(y)})  
         if status is None:
             return JsonResponse({"Marked Task": list(x), "UnMarked Task": list(y)})
         else :
              return JsonResponse({"Error": "Enter valid status"}, status = 400)
     else:
         return JsonResponse({"Error": "You are not Login"}, status = 400)
    else :
       return JsonResponse({"error" :"method not allowed"}, status = 405)
   
   


    
    
             
        