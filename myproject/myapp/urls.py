from django.contrib import admin
from django.urls import path, re_path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # Template route
#     path('mytemplate/', views.mytemplate, name='mytemplate'),
#     # re_path(r'^fooddata/(?P<fooddata>[\w -]+)/?:(?P<item_name>[\w -]*)/)?$', views.fooddata, name='fooddata'),
# # re_path(r'^fooddata/(?P<item_name>[\w -]+)/$', views.fooddata, name='fooddata'),
# #    path('fooddata/<str:item_name>/', views.fooddata, name='fooddata'),
#     # Divide by zero route to test custom 500 error
#     path('dv/', views.dv, name='dv'),
#     path ('testimage/', views.testimage, name='testimage'),
#     path ('events/', views.events, name='events'),
#     # Fixed: ' eventbooking' se leading space hataya taaki {% url 'eventbooking' %} theek se chale
#     path('booking/', views.eventbooking, name='eventbooking'),
#     path('eventbook/<str:eventdetails>/', views.eventbook, name='eventbook'),
#     # Application routes
#     path('studentdetails/', views.studentdetails, name='studentdetails'),
#     path('std/', views.std, name='std'),
#     path('std1/', views.std1, name='std1'),
#     path('std2/', views.std2, name='std2'),
#     path('food/<str:food_value>/', views.fooddie, name='fooddie'),
#     path('mart/', views.mart, name='mart'),
#     path('calculator/', views.calculator, name='calculator'),\
#     path('temp/', views.temp, name='temp'),
   
#     # Regular expression routes
#     re_path(r'^customer/(?P<customer_id>\d+)/$', views.customer, name='customer'),
#     re_path(r'^dob/(?P<dob>\d{4}-\d{2}-\d{2})/$', views.dob, name='dob'),
#     re_path(r'^menu/(?P<category>[\w -]+)/(?:(?P<subcat>[\w -]*)/)?$', views.menu, name='menu'),
#     # re_path(r'^fooddata/(?P<fooddata>[\w -]+)/?:(?P<item_name>[\w -]*)/)?$', views.fooddata, name='fooddata'),
#     path('csstest/', views.csstest, name='csstest'),
#     path('plan/', views.plan, name='plan'),
#     path('phones/',views.phones, name='phone'),
#     path('umar/',views.umar, name='umar'),
#     path('base/',views.base),
#     path('home/',views.home),
#     path('about/',views.about),
#     path ('greet/<str:name>/<str:time>',views.greet),
#     path('dish/<str:food>',views.dishes),
#     path('calc/',views.calc),
#     path('depart/',views.departments),
#     path('depdet/<str:department_name>/',views.department_details),










    path('tempform/',views.tempform),
    path('students/',views.student_result),
    path('stdetails/<int:rno>/',views.stdeatils),
    path('student/', views.student),
    path('htmlform/', views.htmlform, name='htmlform'),

    path('validate/', views.validate, name='validate'),
    path('inputform1/', views.form_submission, name='inputform1'),
    path('inputform2/', views.form_submission, name='inputform1'),
    path('insertblogpost/', views.insertblogpost, name='insertblogpost'),

    # Session routes
    path('session/set/', views.set_session, name='set_session'),
    path('session/get/', views.get_session, name='get_session'),
    path('session/delete/', views.delete_session, name='delete_session'),

    # Cookie routes
    path('cookie/', views.cookie_home, name='cookie_home'),
    path('cookie/set/', views.set_cookie, name='set_cookie'),
    path('cookie/get/', views.get_cookie, name='get_cookie'),
    path('cookie/delete/', views.delete_cookie, name='delete_cookie'),
    path('cookieview1/', views.cookieview1, name='cookieview1'),
    path('cookieview2/', views.cookieview2, name='cookieview2'),
    path('cookieview3/', views.cookieview3, name='cookieview3'),
    path('lastvisitedpage/', views.lastvisitedpage, name='lastvisitedpage'),
    path('simpleform/', views.simpleform, name='simpleform'),

    
















    
    path('books/', views.displaybooks ),
    path('books/count/', views.countbook ),
    path('books/avg/', views.avg ),
    path('books/update/', views.update),

    re_path(r'^user/(?P<username>[a-zA-Z]*)/$',views.userpfp),
]


         