from django.contrib import admin
from .models import Order, Product , Category , Comment ,Customer , OrderItem ,  Discount
from django.db.models import Count



@admin.register(Product)

class Productadmin(admin.ModelAdmin):
    list_display = ['id' , 'name' , 'unit_price' ,'inventory_status' , 'datetime_created', 'num_of_comments' , ]
    list_per_page = 10
    list_editable = ['unit_price']
    list_select_related = ['Categury']
    list_filter = ['datetime_created' , 'category',]
    search_fields = ['name']
    exclude = [' Discount']
    prepopulated_fields = {
        'slug' : ['name']
    }

    def get_queryset(self, request):
        return super()\
            .get_queryset(request)\
            .prefetch_related('comment')\
            .annotate(
                comment_count=Count('comment')
            )

    def inventory_status(self , Product):
        if Product.inventory < 5 :
            return 'Low'
        if Product.inventtory > 5 :
            return 'High'
        return 'Medium'

    @admin.display(ordering='Categury__title')
    def Categury_title(self,Product):
        return Product.Categury.title

    @admin.display(description='# comment' , ordering = 'comment_count')
    def num_of_comments(self , product):
        return product.comments_count

    @admin.action(description="clear inventory")
    def clear_inventory(self , request , queryset):
        clear_inventory = queryset.update(inventory=0)

        self.message_user(
            request,
            f'{clear_inventory}of products inventories cleared'
        )




@admin.register(Order)

class Orderadmin(admin.ModelAdmin):
    list_display = ['id' , 'customer', 'status']
    ordering = ['datetime_created']
    list_per_page = 10
     

    def get_queryset(self, request):
        return super()\
            .get_queryset(request)\
            .prefetch_related('items')\
            .annotate(
                item_count=Count('item')
            )


    @admin.display(ordering='item__count')
    def num_of_items(self , order):
        return order.items.count

    

@admin.register(Comment)

class Commentadmin(admin.ModelAdmin):
    list_display = ['id' , 'status' , 'product']
    list_editable = ['status']
    list_per_page = 10
    list_display_links = ['product']
    autocomplete_fields = ['product']



@admin.register(Customer)

class Customeradmin(admin.ModelAdmin):
    list_display = ['first_name' , 'last_name' , 'phone_number']
    list_per_page = 10
    ordering = ['first_name' , 'last_name']
    search_fields = ['last_name__istartswith' , 'first_name__istartswith']


@admin.register(OrderItem)

class orderitemadmin(admin.ModelAdmin):
    list_display = ['order' , 'product' , 'unit_price' , 'quantity']
    autocomplete_fields = ['product',]