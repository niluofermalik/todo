from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Task
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout

#api
from rest_framework.decorators import api_view
from rest_framework.response import Response 
from .models import Product
from .serializer import productSerializer


from rest_framework import mixins, generics
from .models import Student
from .serializer import studentSerializer

# Viewset
from rest_framework.viewsets import ModelViewSet
 



# get&post
# retrieve(single)&update&delete
class StudentListCreate(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = studentSerializer

    def get(self, request):
        return self.list(request)
    def post(self, request):
        return self.create(request)
    

# retrieve(single)&update&delete
class StudentDetail(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = studentSerializer


    def get(self, request , pk ):
        return self.retrieve(request , pk=pk)
    
    def put(self, request , pk):
        return self.update(request,pk=pk)
    
    def delete(self , request ,pk):
        return self.destroy(request, pk=pk)


# shorter way generics
class StudentListCreate(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = studentSerializer


# retrieve(single)&update&delete
class StudentDetail(generics.RetrieveUpdateDestroyAPIView):
     queryset = Student.objects.all()
     serializer_class = studentSerializer




@login_required
def home(request):
    if request.method == 'POST':
        task_text = request.POST.get('task')
        if task_text:
            Task.objects.create(user=request.user, task=task_text)
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'home.html', {'tasks': tasks})

#Authntication
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


@login_required
def edit_task(request, task_id):
    task = Task.objects.get(id=task_id, user=request.user)
    if request.method == 'POST':
        new_task = request.POST.get('task')
        task.task = new_task
        task.save()
        return redirect('home')
    return render(request, 'edit.html', {'task': task})

@login_required
def delete_task(request, task_id):
    Task.objects.filter(id=task_id, user=request.user).delete()
    return redirect('home')

@login_required
def user_logout(request):
    logout(request)
    return redirect('login')

#staffuser
@login_required
def staff_page(request):
    if request.user.is_staff:
        return HttpResponse("Welcome staff user")
    else:
        return HttpResponse("Access Denied")

#superuser
@login_required
def admin_page(request):
    if request.user.is_superuser:
        return HttpResponse("Welcome admin user")
    else:
        return HttpResponse("Only admin allowed")
    



#api
#Get - List All products
@api_view(['GET'])
def product_list(request):
    products = Product.objects.all()
    serializer = productSerializer(products, many=True)
    return Response(serializer.data)  

@api_view(['POST'])
def product_create(request):
    serilizer = productSerializer(data=request.data)

    if serilizer.is_valid():
        serilizer.save()
        return Response(serilizer.data)
    return Response(serilizer.errors)


@api_view(['PUT'])
def product_update(request, pk):
    try:
        product = Product.objects.get(id=pk)
    except Product.DoesNotExist:
        return Response({"error": "product not found"})
    serializer = productSerializer(product, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response ({"message": "product delete successfully"})




@api_view(['DELETE'])
def product_delete(request, pk):
    try:
        product = Product.objects.get(id=pk)
    except Product.DoesNotExist:
        return Response({"error": "product not found"})
    product.delete()
    return Response({"message": "product delete successfully"})



@api_view(['GET'])
def product_detail(request,pk):
    try:
        product = Product.objects.get(id=pk)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"})
    
    serializer = productSerializer(product)
    return Response(serializer.data)



# Viewset
class StudentViewSet(ModelViewSet):
    queryset= Student.objects.all()
    serializer_class = studentSerializer

#filters
from rest_framework.decorators import api_view
from rest_framework.response import Response 
from .models import Product
from .serializer import productSerializer
from .filters import ProductFilter

@api_view(['GET'])
def product_lists(request):
    queryset = Product.objects.all()

#filtering
    Product_filter = ProductFilter(request.GET, queryset=queryset)
    queryset = Product_filter.qs
#search
    search = request.GET.get('search')
    if search:
        queryset = queryset.filter(name_icontains=search)
#ordering
    ordering = request.GET.get('ordering')
    if ordering:
        queryset = queryset.order_by(ordering)
    serializer = productSerializer(queryset,many=True)
    return Response(serializer.data)


# ?search=laptop
# ?category=novel
# filter max_price=500