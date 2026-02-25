from django.db import models
from users.models import CustomUser


class Category(models.Model):
    name=models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Product(models.Model):
    author=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    title=models.CharField(max_length=150)
    brand=models.CharField(max_length=200)
    desc=models.TextField()
    price=models.DecimalField(max_digits=20,decimal_places=2)
    percent = models.IntegerField(default=0, null=True, blank=True)
    discount_price=models.DecimalField(max_digits=20,decimal_places=2,null=True,blank=True)
    address=models.CharField(max_length=100)
    phone_number=models.CharField(max_length=13)
    tg_username=models.CharField(max_length=100)
    date=models.DateTimeField(auto_now_add=True)
    stock=models.IntegerField()


    def save(self,*args,**kwargs):
        if self.percent:
            self.discount_price=self.price-((self.price/100)*self.percent)
        super(Product,self).save(*args,**kwargs)



    def __str__(self):
        return self.title



class ProductImage(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='product_images')


class Comment(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    author=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    body=models.CharField(max_length=500)
    date=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.author.username

