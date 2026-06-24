from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('prayanzAd/', views.home, name='home'),
    # path('packages/<int:id>/', views.packages, name='packages'),

    # login logout
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # custom admin panel
   path('package_list/', views.package_list, name='package_list'),
    path('package/add/', views.add_package, name='add_package'),
    path('package/edit/<int:id>/', views.edit_package, name='edit_package'),
    path('package/delete/<int:id>/', views.delete_package, name='delete_package'),
    path('toggle-home/<int:pk>/', views.toggle_add_to_home, name='toggle_add_to_home'),
    path('categories/', views.category_list, name='category_list'),

path('add-category/', views.add_category, name='add_category'),
path('category-toggle-home/<int:pk>/', views.toggle_category_home, name='toggle_category_home'),

path('edit-category/<int:id>/', views.edit_category, name='edit_category'),

path('delete-category/<int:id>/', views.delete_category, name='delete_category'),


path('gallery/', views.gallery_list, name='gallery_list'),
path('gallery/add/', views.add_photo, name='add_photo'),
path('gallery/delete/<int:id>/', views.delete_photo, name='delete_photo'),
path('gallery/update/', views.gallery_update, name='gallery_update'),


path('add_blog/', views.add_blog, name='add_blog'),
path('edit_blog/<int:id>/', views.edit_blog, name='edit_blog'),
path('blog/', views.blog_list, name='blog'),
path('delete-blog/<int:id>/', views.delete_blog, name='delete_blog'),

path('add_destination/',views.add_destination,name='add_destination'),
path('destination_list/',views.destination_list,name='destination_list'),
path('edit_destination/<int:pk>/',views.edit_destination,name='edit_destination'),
path('delete_destination/<int:pk>/',views.delete_destination,name='delete_destination'),
path('toggle_destination_home/<int:pk>/',views.toggle_destination_home,name='toggle_destination_home'),

path('add_days/',views.add_days,name='add_days'),
path('days_list/',views.days_list,name='days_list'),
path('edit_days/<int:pk>/',views.edit_days,name='edit_days'),
path('delete_days/<int:pk>/',views.delete_days,name='delete_days'),

path('',views.index,name='index'),
path('userblog/',views.blog,name='userblog'),
path('blog_detail/<int:pk>/',views.blog_detail,name='blog_detail'),
path('package_details/<int:pk>/',views.package_details,name='package_details'),
path('about/',views.about,name='about'),
path('contact/',views.contact,name='contact'),
path('flighttickets/',views.flighttickets,name='flighttickets'),
path('forex/',views.forex,name='forex'),
path('user-gallery/',views.gallery,name='user-gallery'),
path('international/<str:type>/<int:pk>/',views.international,name='international'),
path('northkerala/',views.northkerala,name='northkerala'),
path('visa/',views.visa,name='visa'),
path('destinations/',views.destinations,name='destinations'),
path('package_grid/',views.package_grid,name='package_grid'),
path('travel_insurance/',views.travel_insurance,name='travel_insurance')


]