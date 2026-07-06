"""
Definition of views.
"""

from datetime import datetime
from django.shortcuts import render,redirect
from django.http import HttpRequest
from .dao import UsersDao,ImagelistDao,RecognitionlistDao
from .entity import Users,Imagelist,Recognitionlist
from .core.yolotrain.yolotrainUtil import YolotrainUtil
import json
import os
import shutil
import os.path
import stat
from datetime import datetime
import base64
import uuid




def login(request):
    if request.method == 'GET':

        return render(
            request,
            'app/login.html',
            {
                'title':'登录页面',
            }
        )
    else:
        UserName     = request.POST.get('UserName')
        PWD          = request.POST.get('PWD')
        UserType     = request.POST.get('UserType')

        userDao = UsersDao.UsersDao()
        users   = userDao.check_login(UserName,PWD,UserType);
        if users == None:
            return render(
                request,
                'app/login.html',
                {
                }
            )
        
        request.session["user"]   = json.dumps(users,ensure_ascii=False,default=users.users_encoder)
        request.session["userName"]   = users.UserName
        request.session["userType"]   = users.UserType  
        #user  = json.loads(request.session["user"], object_hook=Users.Users().users_decoder)                  
        if UserType=="管理员":
            return redirect("adminUsers")
        else:
            return redirect("usersImage")


def logout(request):
    request.session["user"] = ""
    request.session["userName"]= ""
    request.session["userType"]   = ""
    return redirect("login")
        

def regsiter(request):
    if request.method == 'GET':

        return render(
            request,
            'app/regsiter.html',
            {
                'title':'登录页面',
                'year':datetime.now().year,
            }
        )
    else:
        UserName     = request.POST.get('UserName')
        PWD          = request.POST.get('PWD')
        ConfirmPWD     = request.POST.get('ConfirmPWD')
        if PWD != ConfirmPWD:
            return render(
                request,
                'app/regsiter.html',
                {
                }
            )


        userDao = UsersDao.UsersDao()
        users   = userDao.check_exist(UserName,'普通用户');
        if users != None:
            return render(
                request,
                'app/regsiter.html',
                {
                }
            )


        users = Users.Users()
        users.UserName = UserName
        users.PWD = PWD
        users.UserType = '普通用户'
        userDao = UsersDao.UsersDao()
        userDao.insert(users);   
        
        userDao = UsersDao.UsersDao()
        users   = userDao.check_exist(UserName,'普通用户');
        request.session["user"]     = json.dumps(users,ensure_ascii=False,default=users.users_encoder)
        request.session["userName"] = users.UserName
        request.session["userType"] = users.UserType  
              
        return redirect('usersImage')








#管理员
def adminUsers(request):
    """Renders the home page."""
    assert isinstance(request, HttpRequest)
    
    usersDaos = UsersDao.UsersDao()
    datas = usersDaos.select_all()

    return render(
        request,
        'app/adminUsers.html',
        {
            'datas':datas,
        }
    )

def adminUsersAdd(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
    
    if request.method == 'GET':
        return render(
            request,
            'app/adminUsersAdd.html',
            {
                'year':datetime.now().year,
            }
        )
    else:
        
        UserName = request.POST.get('UserName')
        PWD = request.POST.get('PWD')
        UserType = request.POST.get('UserType')
        
        userDao = UsersDao.UsersDao()
        users   = userDao.check_login(UserName,PWD,UserType);
        if users != None:
            return render(
                request,
                'app/adminUsersAdd.html',
                {
                }
            )
        
        users       = Users.Users()
        users.UserName = UserName
        users.PWD      = PWD
        users.UserType = UserType
        usersDaos      = UsersDao.UsersDao()
        usersDaos.insert(users)
        return redirect('adminUsers')

def adminUsersEdit(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    if request.method == 'GET':
        
        ids = request.GET.get('id')
        entity = UsersDao.UsersDao().select_single(ids)
        return render(
            request,
            'app/adminUsersEdit.html',
            {
                'entity':entity,
            }
        )
    else:
        Id = request.POST.get('Id')
        UserName = request.POST.get('UserName')
        PWD = request.POST.get('PWD')
        UserType = request.POST.get('UserType')
        
        users = Users.Users()
        users.Id = Id
        users.UserName = UserName
        users.PWD = PWD
        users.UserType = UserType
        usersDaos = UsersDao.UsersDao()
        usersDaos.update(users)
        return redirect('adminUsers')

def adminUsersDelete(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    ids = request.GET.get('id')
    UsersDao.UsersDao().delete(ids)
    return redirect("adminUsers")




def adminUsersRecognition(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    recognitionlistDaos = RecognitionlistDao.RecognitionlistDao()
    datas = recognitionlistDaos.select_all()   
    
    return render(
        request,
        'app/adminUsersRecognition.html',
        {
            'datas':datas,
        }
    )



def adminUsersRecognitionDelete(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    ids = request.GET.get('id')
    RecognitionlistDao.RecognitionlistDao().delete(ids)
    return redirect("adminUsersRecognition")


























#普通用户
def usersImage(request):
    """Renders the home page."""
    assert isinstance(request, HttpRequest)
    imagelistDaos = ImagelistDao.ImagelistDao()
    user  = json.loads(request.session["user"], object_hook=Users.Users().users_decoder)     
    datas = imagelistDaos.select_all_select_all_byUserId(user.Id)

    return render(
        request,
        'app/usersImage.html',
        {
            'datas':datas,
        }
    )

def usersImageAdd(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
                   
    if request.method == 'GET':
        return render(
            request,
            'app/usersImageAdd.html',
            {
            }
        )
    else:
        #Id = request.POST.get('Id')
        user  = json.loads(request.session["user"], object_hook=Users.Users().users_decoder)           
        UserId = user.Id
        
        files = request.FILES.get('ImageName')     
        if files == None:
            return render(
                request,
                'app/usersImageAdd.html',
                {
                }
            )        
        
        try:
            content_type = files.content_type
            if "image" in content_type:
                pass
            else:
                return render(
                    request,
                    'app/usersImageAdd.html',
                    {
                    }
                ) 
        except :
            return render(
                request,
                'app/usersImageAdd.html',
                {
                }
            ) 
        
        current_path = os.getcwd()
        
        file_name = str(uuid.uuid4()) + ".jpg"
        file_path    = os.path.join(current_path+"\\app\\static\\app\\uploads\\",file_name)
        with open(file_path, 'wb+') as destination:
            for chunk in files.chunks():
                destination.write(chunk)     
        

        imagelist = Imagelist.Imagelist()
       
        imagelist.UserId     = UserId
        imagelist.ImageName  = file_name
        imagelist.CreateTime = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        imagelistDaos = ImagelistDao.ImagelistDao()
        imagelistDaos.insert(imagelist)
        return redirect('usersImage')

def usersImageEdit(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    if request.method == 'GET':
        ids = request.GET.get('id')
        imagelists = ImagelistDao.ImagelistDao().select_single(ids)
        
        return render(
            request,
            'app/usersImageEdit.html',
            {
                'imagelists':imagelists
            }
        )
    else:
        Id         = request.POST.get('Id')
        UserId     = request.POST.get('UserId')
        OImageName = request.POST.get('ImageName1')
        CreateTime = request.POST.get('CreateTime')
        
        files = request.FILES.get('ImageName')    
        if files !=None:
            try:
                content_type = files.content_type
                if "image" in content_type:
                    pass
                else:
                    return render(
                        request,
                        'app/adminContributingAuthorEdit.html',
                        {
                            'title':'登录页面',
                            'year':datetime.now().year,
                        }
                    )
            except :
                 return render(
                        request,
                        'app/adminContributingAuthorEdit.html',
                        {
                            'title':'登录页面',
                            'year':datetime.now().year,
                        }
                 ) 
            current_path = os.getcwd()
        
            file_name = str(uuid.uuid4()) + ".jpg"
            file_path    = os.path.join(current_path+"\\app\\static\\app\\uploads\\",file_name)
            with open(file_path, 'wb+') as destination:
                for chunk in files.chunks():
                    destination.write(chunk)   
            OldPhoto = file_name        


        imagelist = Imagelist.Imagelist()
        imagelist.Id = Id
        imagelist.UserId = UserId
        imagelist.ImageName = OldPhoto
        imagelist.CreateTime = CreateTime
        imagelistDaos = ImagelistDao.ImagelistDao()
        imagelistDaos.update(imagelist)
        return redirect('usersImage')

def usersImageDelete(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    ids = request.GET.get("id")
    imagelistDaos = ImagelistDao.ImagelistDao()
    datas = imagelistDaos.delete(ids)
    return redirect('usersImage')




def usersRecognition(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
  
    user  = json.loads(request.session["user"], object_hook=Users.Users().users_decoder)     
    datas  = ImagelistDao.ImagelistDao().select_all_select_all_byUserId(user.Id)
    if request.method == 'GET':
                
        return render(
            request,
            'app/usersRecognition.html',
            {
                'datas':datas
            }
        )
    else:
        ids = request.POST.get('ImageName')     
        imagelist = ImagelistDao.ImagelistDao().select_single(ids)     

        recognitionlist           = Recognitionlist.Recognitionlist()
        recognitionlist.UserId       = user.Id
        recognitionlist.ImageListId     = imagelist.Id
        yolotrainUtil =  YolotrainUtil()
        yolotrainUtil.img_file_path = os.path.join(os.getcwd()+"\\app\\static\\app\\uploads\\",imagelist.ImageName)
        result  = yolotrainUtil.start_()
        recognitionlist.RecognitionResult = result
        recognitionlist.RecongnitionTime = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        recognitionlistDao = RecognitionlistDao.RecognitionlistDao()
        recognitionlistDao.insert(recognitionlist)
        
        images = imagelist.ImageName
        result  = "识别结果：\r\n"+result+"\r\n"
        result += "识别时间:"+recognitionlist.RecongnitionTime+"\r\n"

        return render(
            request,
            'app/usersRecognition.html',
            {
                'datas':datas,                
                'images':images,
                'result':result,
            }
        )