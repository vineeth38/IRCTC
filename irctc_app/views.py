from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
import json
from .serializers import UserSerializer,TrainsSerializer
from django.views.decorators.csrf import csrf_exempt
import bcrypt
from .models import Users,Trains,Bookings
# Create your views here.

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
                password=SData['password'],
                is_admin=SData.get("is_admin", False)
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
                    return JsonResponse({
        "status": "login successful",
        "is_admin": User.is_admin
    })
                else:
                    return JsonResponse({"status":"login Failed incorrect password"})
        except:
            return JsonResponse({"status":"User Does not Exist with this email please register first"})
@csrf_exempt
def add_train(req):
    if req.method == 'POST':
        data = json.loads(req.body)

        admin_email = req.headers.get("email")

        if not admin_email:
            return JsonResponse({"error": "Email required in headers"}, status=400)

        try:
            user = Users.objects.get(email=admin_email)
        except Users.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=404)

        
        if not user.is_admin:
            return JsonResponse({"error": "Only admin can add trains"}, status=403)

       
        train = Trains.objects.create(
            source=data['source'],
            destination=data['destination'],
            date=data['date'],
            availabilty=data['availabilty']
        )

        return JsonResponse({"status": "Train added successfully"})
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
    if req.method != "POST":
        return JsonResponse({"error": "Invalid request method"}, status=405)

    # Read request body
    data = json.loads(req.body)
    train_id = data.get("id")
    passenger_list = data.get("passengers", [])

    number_of_passengers = len(passenger_list)

    # Validate train
    try:
        train_instance = Trains.objects.get(id=train_id)
    except Trains.DoesNotExist:
        return JsonResponse({"error": "Train not found"}, status=404)

    # Serialize existing train
    train_serialized = TrainsSerializer(train_instance).data
    available_seats = train_serialized["availabilty"]

    # Check availability
    if available_seats < number_of_passengers:
        return JsonResponse({"error": "Not enough seats available"}, status=400)

    # Update availability
    updated_availability = available_seats - number_of_passengers
    update_data = {"availabilty": updated_availability}

    update_serializer = TrainsSerializer(train_instance, data=update_data, partial=True)

    if update_serializer.is_valid():
        update_serializer.save()
    else:
        return JsonResponse({"error": update_serializer.errors}, status=400)

    # Save booking details
    booking_data = {
        "train_details": json.dumps(train_serialized),   
        "passengers": json.dumps(passenger_list)         
    }

    Bookings.objects.create(**booking_data)

    #Response
    return JsonResponse({
        "message": "Booking successful",
        "updated_train": update_serializer.data,
        "booking_details": booking_data
    })
