from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django_prometheus.models import ExportModelOperationsMixin
import uuid
import os
import re


# class Place(models.Model):
#   owner = models.ForeignKey(User, on_delete=models.CASCADE)
#   name = models.CharField(max_length=255)
#   image = models.CharField(max_length=255)
#   number_of_tables = models.IntegerField(default=1)

  # def __str__(self):
  #   return "{}/{}".format(self.owner.username, self.name)


def generate_random_filename(instance, filename):
    _, ext = os.path.splitext(filename)
    random_name = str(uuid.uuid4().hex)
    new_filename = f"{random_name}{ext}"
    return new_filename


class Category(ExportModelOperationsMixin('Category'),models.Model):
  # place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name="categories")
  name = models.CharField(max_length=50)
  image = models.ImageField(upload_to=generate_random_filename, blank=True, max_length=300)  # Temporarily store locally

  def __str__(self):
    return self.name
  # def get_image(self):
  #   return "/media/"+str(self.image)
    

class MenuItem(ExportModelOperationsMixin('MenuItem'),models.Model):
  # place = models.ForeignKey(Place, on_delete=models.CASCADE)
  category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="menu_items")
  name = models.CharField(max_length=255)
  description = models.TextField(blank=True)
  price = models.IntegerField(default=0)
  is_available = models.BooleanField(default=True)
  day_food = models.BooleanField(default=False, blank=True , verbose_name='would you want to pin this food ? ')
  image = models.ImageField(upload_to=generate_random_filename, blank=True, max_length=300)
    
  def __str__(self):
    return "{}/{}".format(self.category, self.name)


def validate_phone_number(value):
    pattern = r'^09\d{9}$'  # Replace this with your desired regex pattern for phone numbers
    if not re.match(pattern, value):
        raise ValidationError("Invalid phone number format. Please enter a valid 11-digit phone number.")

class critics_and_suggestions(ExportModelOperationsMixin('critics_and_suggestions'),models.Model):
  name=models.CharField(max_length=255)
  f_name=models.CharField(max_length=255 ,blank=True )
  description=models.TextField(max_length=225)
  phone_number = models.CharField(max_length=11, blank=True, validators=[validate_phone_number])


class Order(ExportModelOperationsMixin('Order'),models.Model):
  PROCESSING_STATUS = "processing"
  COMPLETED_STATUS = "completed"
  STATUSES = (
    (PROCESSING_STATUS, 'Processing'),
    (COMPLETED_STATUS, 'Completed'),
  )
  # place = models.ForeignKey(Place, on_delete=models.CASCADE)
  order = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
  table = models.IntegerField()
  detail = models.TextField(blank=True) # detail : کل سفارش در این قسمت نمایش داده میشود
  amount = models.IntegerField() # Amount : برای مجموع هزینه های سفارش استفاده میشود
  status = models.CharField(max_length=20, choices=STATUSES, default=PROCESSING_STATUS)
  created_at = models.DateTimeField(default=timezone.now)

  def __str__(self):
    return "{}/{}/${}".format( self.table, self.amount)