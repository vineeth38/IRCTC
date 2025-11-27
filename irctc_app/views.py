from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
import json
from .serializers import UserSerializer,TrainsSerializer
from django.views.decorators.csrf import csrf_exempt
import bcrypt
from .models import Users,Trains
# Create your views here.

def sample(req):
    return HttpResponse("App is working")
@csrf_exempt
def sign_up(req):
    if req.method=='POST':
        SData=json.loads(req.body)
        password = SData['password'].encode('utf-8')
        salt=bcrypt.gensalt(12)
        hashed_pswd= bcrypt.hashpw(password,salt).decode("utf-8")
        SData["password"]=hashed_pswd
        Serailized_data=UserSerializer(data=SData)
        if Serailized_data.is_valid():
            Users.objects.create(
                name=SData["name"],
                email=SData["email"],
                password=SData['password']
            )
            return JsonResponse({"data":SData,"status":"Registered successfully"})
        return JsonResponse({"status":"Something went wrong"})
@csrf_exempt
def login(req):
    if req.method=='POST':
        LData=json.loads(req.body)
        password=LData['password']
        try:
            User = Users.objects.get(email=LData['email'])
            if User:
                stored_hashed_pw  = User.password.encode("utf-8")
                entered_pw = password.encode("utf-8")
                if bcrypt.checkpw(entered_pw,stored_hashed_pw):
                    print("Password match")
                    return JsonResponse({"status":"login successfull"})
                else:
                    return JsonResponse({"status":"login Failed incorrect password"})
        except:
            return JsonResponse({"status":"User Does not Exist with this email please register first"})
def trains_list(req):
    allData = Trains.objects.all()
    serializer = TrainsSerializer(allData, many=True)
    return JsonResponse({"data": serializer.data}, safe=False)
@csrf_exempt
def search_trains(req):
    Search_Data=json.loads(req.body)
    S_source=Search_Data['source']
    S_destination=Search_Data['destination']
    S_date=Search_Data['date']
    try:
        trains = Trains.objects.filter(source=S_source,destination=S_destination,date=S_date)
        if trains:
            serializer = TrainsSerializer(trains, many=True)
            return JsonResponse({"data": serializer.data}, safe=False) 
        else:
            return JsonResponse({"status":"Trains not available"})
    except:
        return JsonResponse({"status":"Trains not available"})
@csrf_exempt
def Booking_process(req):
    BData=json.loads(req.body)
    id = BData['id']
    passengers = BData['passengers']

    No_passengers = len(passengers)


    train_obj = Trains.objects.get(id=id)


    train_ser = TrainsSerializer(train_obj)
    S_train = train_ser.data


    if S_train['availabilty'] > No_passengers:
    S_train['availabilty'] = S_train['availabilty'] - No_passengers

   
    serializered = TrainsSerializer(train_obj, data=S_train, partial=True)

    if serializered.is_valid():
        serializered.save()
    else:
        print(serializered.errors)

        return JsonResponse({"data": serializered.data})

    return JsonResponse({"data":S_train})

