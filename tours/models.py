from django.db import models
from django_ckeditor_5.fields import CKEditor5Field

class Category(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='category/')
    add_to_home = models.BooleanField(default=False)
    add_to_dmc = models.BooleanField(default=False)
    add_to_holidays = models.BooleanField(default=False)
    reorder = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['reorder']
    

    def __str__(self):
        return self.name
    
    
class Destination(models.Model):
    title = models.CharField(max_length=200)
    desc  = models.CharField(max_length=255)
    image = models.ImageField(upload_to='destination/')
    add_to_home = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title
   


# class Package(models.Model):
#     destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='packages')  # ✅ ADD THIS
#     category = models.ForeignKey(Category, on_delete=models.CASCADE)
#     name = models.CharField(max_length=202)
#     place = models.CharField(max_length=200)
#     description = CKEditor5Field('Description', config_name='default') # ckeditor
#     price = models.IntegerField()
#     groupsize = models.IntegerField()
#     tourtype = models.CharField(max_length=200)
#     overview = CKEditor5Field('Overview', config_name='default') 
#     highlights = CKEditor5Field('Highlights', config_name='default') 
#     itinery = CKEditor5Field('Itinerary', config_name='default')
#     duration = models.CharField(max_length=200)
#     badge = models.CharField(max_length=200)
#     add_to_home = models.BooleanField(default=False)

#     def __str__(self):
#         return self.name
    
 # added code on 21-04-2026  
class Package(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='packages')  # ✅ ADD THIS
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=202)
    place = models.CharField(max_length=200)
    price = models.IntegerField()
    tourtype = models.CharField(max_length=200,blank=True)
    overview = CKEditor5Field('Overview', config_name='default',blank=True) 
    itinery = CKEditor5Field('Itinerary', config_name='default',blank=True)
    # itinery_title = models.CharField(max_length=255) 
    # itinery_days = models.CharField(max_length=255)
    # itinery_description = CKEditor5Field('Description', config_name='default') 
    duration = models.CharField(max_length=200,blank=True)
    badge = models.CharField(max_length=200, blank=True)
    add_to_home = models.BooleanField(default=False)
    offer_badge = models.CharField(max_length=200, blank=True)
    custom_badge = models.CharField(max_length=200, blank=True)
    features = models.CharField(max_length=255, blank=True, null=True)
    description = CKEditor5Field('Inclusions & Exclusions', config_name='default',null=True,
    blank=True)  

    def __str__(self):
        return self.name


class PackageImage(models.Model):
 package = models.ForeignKey(Package, on_delete=models.CASCADE, related_name='images')
 image = models.ImageField(upload_to='packages/')
 


 def __str__(self):
        return f"{self.package.name} Image"


class Photo(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Photo {self.id}"
    
class Blog(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='blog/')
    desc = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
    
    
# class Days(models.Model):
#     day = models.CharField(max_length=200)
#     title = models.CharField(max_length=200)
#     desc = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)
#     package = models.ForeignKey(Package,on_delete=models.CASCADE)
    
#     def __str__(self):
#         return self.title


 # added code on 21-04-2026  
class Days(models.Model):
    package  = models.ForeignKey(Package,on_delete=models.CASCADE,related_name='days')
    day = models.CharField(max_length=200,blank=True, null=True)
    title = models.CharField(max_length=200,blank=True, null=True)
    desc = CKEditor5Field('Description', config_name='default') 
    created_at = models.DateTimeField(auto_now_add=True)
    
    
    def __str__(self):
        return self.title



    
    
    

    
     
   