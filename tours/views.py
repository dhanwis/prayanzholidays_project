from .models import Category, Package 
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import PackageForm, CategoryForm,PhotoForm,Blog,DayFormSet
from .models import Photo,PackageImage,Destination,Days
from .forms import PhotoForm
from django.contrib import messages
from django.db import transaction


@login_required
def home(request):
    categories = Category.objects.all()
    package_count = Package.objects.count()
    category_count = Category.objects.count()
    blog_count = Blog.objects.count()
    
    return render(request, 'home.html', {
        'categories': categories,
        'package_count': package_count,
        'category_count': category_count,
        'blog_count': blog_count
    })

########################PACKAGES###############################







# @login_required
# def add_package(request):
#     form = PackageForm() # empty formset for GET
#     day_formset = DayFormSet()

#     if request.method == "POST":
#         form = PackageForm(request.POST, request.FILES)
#         if form.is_valid():
#             package = form.save()
#             # bind formset WITH instance now that package exists
#             day_formset = DayFormSet(request.POST,instance=package)
#             if day_formset.is_valid() :
#                 day_formset.save() 
                
#             # get multiple images
#                 images = request.FILES.getlist('images')

#                 for image in images:
#                     PackageImage.objects.create(
#                         package=package,
#                         image=image
#                     )

#                 return redirect('package_list')
#         else:
#             # keep user's day data if PackageForm fails
#             day_formset = DayFormSet(request.POST)

#     return render(request, 'add_package.html', {'form': form,'day_formset':day_formset})

@login_required
def add_package(request):
    form = PackageForm() # empty formset for GET
    day_formset = DayFormSet()

    if request.method == "POST":
        form = PackageForm(request.POST, request.FILES)
        if form.is_valid():
            package = form.save(commit=False)
            selected_features = request.POST.getlist('features')
            package.features = ",".join(selected_features)
            package.save()
            # bind formset WITH instance now that package exists
            day_formset = DayFormSet(request.POST,instance=package)
            if day_formset.is_valid() :
                day_formset.save() 
                
            # get multiple images
                images = request.FILES.getlist('images')

                for image in images:
                    PackageImage.objects.create(
                        package=package,
                        image=image
                    )

                return redirect('package_list')
        else:
            # keep user's day data if PackageForm fails
            day_formset = DayFormSet(request.POST)

    return render(request, 'add_package.html', {'form': form,'day_formset':day_formset})
    
@login_required   
def toggle_add_to_home(request, pk):
    package = get_object_or_404(Package, pk=pk)
    package.add_to_home = not package.add_to_home
    package.save()
    return redirect('package_list')

@login_required
def package_list(request):
    packages = Package.objects.prefetch_related('images').all().order_by('-id')
    return render(request,'package_list.html',{'packages':packages})

@login_required
def delete_package(request,id):
    package = get_object_or_404(Package, id=id)
    package.delete()
    return redirect('package_list')




# @login_required
# def edit_package(request, id):
#     package = get_object_or_404(Package, id=id)
    
#     if request.method == "POST":
#         form = PackageForm(request.POST, request.FILES, instance=package)
#         day_formset = DayFormSet(request.POST, instance=package)
#         if form.is_valid() and day_formset.is_valid():
#             package =form.save()
#             day_formset.save()

#             delete_ids = request.POST.get('delete_images') # HTML-ൽ നിന്ന് ആ ലിസ്റ്റ് എടുക്കുന്നു
#             if delete_ids:
#                 id_list = delete_ids.split(',')
#                 PackageImage.objects.filter(id__in=id_list).delete()
            
#             images = request.FILES.getlist('images')
#             for image in images:
#                 PackageImage.objects.create(package=package, image=image)
                
#             return redirect('package_list')
        
#     else:
#         form = PackageForm(instance=package)
#         day_formset = DayFormSet(instance=package)  # ✅ IMPORTANT

#     return render(request, 'edit_package.html', {'form': form, 'package': package,
#         'day_formset': day_formset   })


@login_required
def edit_package(request, id):
    package = get_object_or_404(Package, id=id)
    
    if request.method == "POST":
        form = PackageForm(request.POST, request.FILES, instance=package)
        day_formset = DayFormSet(request.POST, instance=package)
        
        if form.is_valid() and day_formset.is_valid():
            
            package_obj = form.save(commit=False)
            
            
            selected_features = request.POST.getlist('features')
            package_obj.features = ",".join(selected_features)
            
            
            package_obj.save()
            day_formset.save()

            
            delete_ids = request.POST.get('delete_images')
            if delete_ids:
                id_list = delete_ids.split(',')
                PackageImage.objects.filter(id__in=id_list).delete()
            
          
            images = request.FILES.getlist('images')
            for image in images:
                PackageImage.objects.create(package=package_obj, image=image)
                
            return redirect('package_list')
        
    else:
        form = PackageForm(instance=package)
        day_formset = DayFormSet(instance=package)

    return render(request, 'edit_package.html', {
        'form': form, 
        'package': package,
        'day_formset': day_formset 
    })


################# CATEGORY SECTION##############################

@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request,'category_list.html',{'categories':categories})
    
@login_required
def toggle_category_home(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.add_to_home = not category.add_to_home
    category.save()
    return redirect('category_list')

@login_required
def add_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            new_instance = form.save(commit=False)
            
          
            if not new_instance.add_to_dmc:
                new_order = new_instance.reorder
                with transaction.atomic():
                   
                    existing = Category.objects.filter(reorder=new_order, add_to_dmc=False).first()
                    
                    if existing:
                      
                        last_item = Category.objects.filter(add_to_dmc=False).order_by("-reorder").first()
                        existing.reorder = (last_item.reorder + 1) if last_item else 1
                        existing.save()
                    
                    new_instance.save()
            else:
                
                new_instance.save()
                
            return redirect('category_list')
    else:
      
        last_item = Category.objects.filter(add_to_dmc=False).order_by("-reorder").first()
        next_order = (last_item.reorder + 1) if last_item else 1
        form = CategoryForm(initial={'reorder': next_order})

    return render(request, 'add_category.html', {'form': form})

@login_required
def edit_category(request, id):
    category = get_object_or_404(Category, id=id)
    old_order = category.reorder 

    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            updated_instance = form.save(commit=False)
            
            
            if not updated_instance.add_to_dmc:
                new_order = updated_instance.reorder
                with transaction.atomic():
                   
                    existing = Category.objects.filter(
                        reorder=new_order, 
                        add_to_dmc=False
                    ).exclude(id=id).first()
                    
                    if existing:
                        
                        existing.reorder = old_order
                        existing.save()
                    
                    updated_instance.save()
            else:
                updated_instance.save()
                
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)

    return render(request, 'edit_category.html', {'form': form, 'category': category})

@login_required
def delete_category(request,id):

    category = Category.objects.get(id=id)
    category.delete()

    return redirect('category_list')


#################################PHOTO GALLERY##########################

@login_required
def gallery_list(request):
    photos = Photo.objects.all()
    return render(request, 'gallery_list.html', {'photos': photos})



@login_required
def add_photo(request):

    if request.method == "POST":
        name = request.POST.get('name')
        images = request.FILES.getlist('images')

        for image in images:
            Photo.objects.create(image=image,name=name)

        return redirect('gallery_list')

    return render(request, 'add_photo.html')
    

@login_required
def delete_photo(request, id):

    photo = get_object_or_404(Photo, id=id)
    photo.delete()

    return redirect('gallery_list')

@login_required
def gallery_update(request):

    photos = Photo.objects.all()

    return render(request,'gallery_update.html',{'photos':photos})

@login_required
def add_blog(request):
    if request.method=="POST":
        title = request.POST.get('title')
        image = request.FILES.get('image')
        description = request.POST.get('description')
        
        Blog.objects.create(title=title,image=image,desc=description)
        messages.success(request, 'Blog published successfully!')
        return redirect('add_blog')
    return render(request,'addblog.html')

@login_required
def edit_blog(request, id):
    blog = get_object_or_404(Blog, id=id)

    if request.method == "POST":
        
        blog.title = request.POST.get('title')
        blog.desc = request.POST.get('description')

       
        new_image = request.FILES.get('image')
        if new_image:
            blog.image = new_image

        blog.save()
        messages.success(request, 'Blog updated successfully!')
        return redirect('edit_blog', id=blog.id)

    return render(request, 'updateblog.html', {'blog': blog})

@login_required
def blog_list(request):
    blogs = Blog.objects.all()
    return render(request,'blog.html',{'blogs':blogs})

@login_required
def delete_blog(request, id):
   
    blog = get_object_or_404(Blog, id=id)
    
   
    blog.delete()
    
   
    return redirect('blog') 


@login_required
def add_destination(request):
    if request.method=="POST":
        
        name = request.POST.get('name')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        
        
        Destination.objects.create(title=name,desc=description,image=image)
        messages.success(request, 'Destination added successfully!')
        return redirect('add_destination')
    
    
    return render(request,'destinationadd.html')

@login_required
def edit_destination(request,pk):
    destination = Destination.objects.get(id=pk)
    
    if request.method=="POST":
        destination.title = request.POST.get('name')
        destination.desc = request.POST.get('description')
        new_image = request.FILES.get('image') 
        if new_image:
            destination.image = new_image
        destination.save()
        messages.success(request, 'Destination updated successfully!')
        return redirect('edit_destination', pk=destination.id)
    return render(request,'destination_edit.html',{'destination':destination})
   
   
@login_required
def destination_list(request):
    destinations = Destination.objects.all()
    home_count = Destination.objects.filter(add_to_home=True).count()
    return render(request,'destinationlist.html',{'destinations':destinations,'home_count': home_count})
    

@login_required
def toggle_destination_home(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    destination.add_to_home = not destination.add_to_home
    destination.save()
    return redirect('destination_list')


@login_required
def delete_destination(request,pk):
    destination = Destination.objects.get(id=pk)
    destination.delete()
    messages.success(request, 'Destination deleted successfully!')
    return redirect('destination_list')


# @login_required
# def add_days(request):
#     if request.method=="POST":
#         title = request.POST.get('title')
#         desc = request.POST.get('desc')
#         day =  request.POST.get('day')
#         Days.objects.create(title=title,desc=desc,day=day)
#         messages.success(request, 'Days created successfully!')
#         return redirect('add_days')
    
#     return render(request,'add_days.html')

@login_required
def add_days(request):
    packages = Package.objects.all()
    if request.method=="POST":
        package_id = request.POST.get('package')
        title = request.POST.get('title')
        desc = request.POST.get('desc')
        day =  request.POST.get('day')
        if package_id:
            package_obj = Package.objects.get(id=package_id)
            Days.objects.create(package=package_obj,title=title,desc=desc,day=day)
            messages.success(request, 'Days created successfully!')
            return redirect('add_days')
    
    return render(request,'add_days.html', {'packages': packages})

# @login_required
# def edit_days(request,pk):
#     days = Days.objects.get(id=pk)
    
#     if request.method=="POST":
#         days.title = request.POST.get('title')
#         days.desc = request.POST.get('desc')
#         days.day = request.POST.get('day')
        
#         days.save()
#         messages.success(request, 'Days updated successfully!')
#         return redirect('edit_days', pk=days.id)
#     return render(request,'days_edit.html',{'days':days})


@login_required
def edit_days(request,pk):
    days = Days.objects.get(id=pk)
    packages = Package.objects.all()
    
    if request.method=="POST":
        package_id = request.POST.get('package')
        
        if package_id:
            package_obj = Package.objects.get(id=package_id)
            days.package = package_obj
            days.title = request.POST.get('title')
            days.desc = request.POST.get('desc')
            days.day = request.POST.get('day')
        
            days.save()
            messages.success(request, 'Days updated successfully!')
            return redirect('edit_days', pk=days.id)
    return render(request,'days_edit.html',{'days':days,'packages': packages})



@login_required
def days_list(request):
    days = Days.objects.all()
    return render(request,'days_list.html',{'days':days})

@login_required
def delete_days(request,pk):
    days = Days.objects.get(id=pk)
    days.delete()
    messages.success(request, 'Days deleted successfully!')
    return redirect('days_list')



def index(request):
    categories = Category.objects.filter(add_to_home=True)
    destinations = Destination.objects.filter(add_to_home=True)[:6]
    packages = Package.objects.filter(add_to_home=True)
    
 
    
   
    return render(request,'user/index.html',
        {
        'categories': categories,
        'destinations':destinations,
        'all_packages': packages
        
        })


def blog(request):
    blogs = Blog.objects.all()
    return render(request,'user/userblog.html',{'blogs':blogs})


def blog_detail(request,pk):
    
    blog = Blog.objects.get(id=pk)
    return render(request,'user/blog_detail.html',{'blog':blog})


# def package_details(request,pk):
#     package = Package.objects.get(id=pk)
#     days  = Days.objects.all()
#     return render(request,'user/package-details.html',{'package':package,'days':days})


def package_details(request,pk):
    package = Package.objects.get(id=pk)
    days  = Days.objects.filter(package=package)
    return render(request,'user/package-details.html',{'package':package,'days':days})


def about(request):
    return render(request,'user/about.html')


def contact(request):
    return render(request,'user/contact.html')


def flighttickets(request):
    return render(request,'user/FlightTickets.html')


def forex(request):
    return render(request,'user/forex.html')


def gallery(request):
    galleries = Photo.objects.all()
    return render(request,'user/gallery.html',{'galleries':galleries})


def international(request, pk, type):
    if type == 'destination':
        destination = Destination.objects.get(id=pk)
        packages = destination.packages.all()
        context = {
            'packages': packages,
            'title': destination.title
        }

    elif type == 'category':
        category = Category.objects.get(id=pk)
        packages = Package.objects.filter(category=category)
        context = {
            'packages': packages,
            'title': category.name
        }

    return render(request, 'user/international.html', context)


def northkerala(request):
    return render(request,'user/northkerala.html')


def visa(request):
    return render(request,'user/visa.html')


def destinations(request):
    destinations = Destination.objects.all()
    
    return render(request,'user/destinations.html',{'destinations':destinations})

def package_grid(request):
    categories  = Category.objects.all()
    return render(request,'user/package-grid.html',{'categories':categories})

def travel_insurance(request):
    
    return render(request,'user/travel_insurance.html')





