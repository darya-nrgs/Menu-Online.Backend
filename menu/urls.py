from django.urls import path

from .views import MenuItemList, MenuItemDetail, CategoryList, CategoryDetail, OrderList, OrderDetail, \
    OrderDetail_SuperUser, create_payment_intent, UserDetail, Userlist, CriticsSuggestionsDetail, \
    CriticsSuggestionsCreate, CriticsSuggestionsList, export_phone_numbers

urlpatterns = [

    path('categories/', CategoryList.as_view(),name = 'categories'),
    path('categories/<pk>', CategoryDetail.as_view() , name = 'category'),


    path('menuitems/', MenuItemList.as_view() , name = 'menuitems'),
    path('menuitems/<pk>', MenuItemDetail.as_view(), name = 'menuitem'),

    path('orders/', OrderList.as_view() , name = 'orders'),
    path('orders/<pk>', OrderDetail.as_view() , name = 'order'),
    path('orders_superuser/<pk>', OrderDetail_SuperUser.as_view() , name= 'order_superuser'),

    path('create_payment_intent/', create_payment_intent , name = 'create_payment_intent'),

    path('users/<pk>', UserDetail.as_view() , name = 'user'),
    path('users/', Userlist.as_view(), name='users'),

    path('CriticsSuggestions/', CriticsSuggestionsCreate.as_view() , name='CriticsSuggestions'),
    path('CriticsSuggestionsList/', CriticsSuggestionsList.as_view() , name='CriticsSuggestionsList'),
    path('CriticsSuggestions/<pk>', CriticsSuggestionsDetail.as_view() , name = 'CriticsSuggestion'),
    path('api/excel-download/', export_phone_numbers, name='excel-download'),
    # re_path('',views.home)
    
]

