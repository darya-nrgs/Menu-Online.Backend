from .models import MenuItem , Category , Order ,critics_and_suggestions
from .serializers import MenuItemSerializer , OrderSerializer , OrderSerializer_SuperUser , CategorySerializer , UserSerializer ,Critics_Suggestions_serializers
from rest_framework import generics
from .permissions import IsSuperUser,IsSuperUserOrStaffReadOnly, IsSuperUserOrReadOnly , IsStaffOrReadOnly  , IsStaffOrReadOnly_ , IsSuperUserOrReadOnly_ , IsOwner
from django.views.decorators.csrf import csrf_exempt
import json
from django.http import JsonResponse

from django.contrib.auth.models import User

class CategoryList(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsSuperUserOrReadOnly , IsStaffOrReadOnly]


class CategoryDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsSuperUserOrReadOnly_ ,IsStaffOrReadOnly_ ]


class MenuItemList(generics.ListCreateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [IsSuperUserOrReadOnly , IsStaffOrReadOnly]


class MenuItemDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [IsSuperUserOrReadOnly_ , IsStaffOrReadOnly_]


@csrf_exempt
def create_payment_intent(request):
 
    data = json.loads(request.body)
      
    order = Order.objects.create(
    table = data['table'],
    detail = json.dumps(data['detail']),
    amount = data['amount'],
      
    )

    return JsonResponse({
      "success": True,
      "order": order.id,
    })


class CriticsSuggestionsCreate(generics.CreateAPIView):
    queryset = critics_and_suggestions.objects.all()
    serializer_class = Critics_Suggestions_serializers
    # permission_classes=[permissions.IsAdminUser]


class CriticsSuggestionsList(generics.ListAPIView):
    queryset = critics_and_suggestions.objects.all()
    serializer_class = Critics_Suggestions_serializers
    permission_classes=[IsSuperUser]

    
class CriticsSuggestionsDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = critics_and_suggestions.objects.all()
    serializer_class = Critics_Suggestions_serializers
    permission_classes = [IsSuperUserOrStaffReadOnly]

class OrderList(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer_SuperUser
    permission_classes = [IsSuperUser , IsSuperUserOrStaffReadOnly]


class OrderDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsOwner]


class OrderDetail_SuperUser(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer_SuperUser
    permission_classes = [IsSuperUser ,IsSuperUserOrStaffReadOnly]


class UserDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    permission_classes = [IsSuperUserOrReadOnly_]
    def get_queryset(self):
        return self.queryset.filter(is_active=True)
    

class Userlist(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    permission_classes = [IsSuperUserOrReadOnly_]
    def get_queryset(self):
        return self.queryset.filter(is_active=True)


#exel view

# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# import mimetypes
# import os
# from .scrept import exel
#
# class ExcelDownloadView(APIView):
#     exel()
#     def get(self, request):
#         excel_file_path = 'menu/phone_numbers.xlsx'
#         if os.path.exists(excel_file_path):
#             with open(excel_file_path, 'rb') as excel_file:
#                 content_type, _ = mimetypes.guess_type(excel_file_path)
#                 response = Response(excel_file.read(), content_type=content_type)
#                 response['Content-Disposition'] = f'attachment; filename="{excel_file_path}"'
#                 return response
#         else:
#             return Response({'message': 'File not found'}, status=status.HTTP_404_NOT_FOUND)

from django.http import HttpResponse
from rest_framework.decorators import api_view

from menu.phone_exel.scrept import exel


@api_view(['GET'])
def export_phone_numbers(request):
    exel()
    # Generate the Excel file first (using the previous code)
    # Then, serve the generated Excel file as a response
    excel_file_path = 'menu/phone_exel/phone_numbers.xlsx'

    with open(excel_file_path, 'rb') as excel_file:
        response = HttpResponse(excel_file.read(),
                                content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = 'attachment; filename=phone_numbers.xlsx'
        return response
