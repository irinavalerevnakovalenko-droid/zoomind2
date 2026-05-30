from django.contrib import admin
from .models import Order, OrderItem
from django import forms

class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = '__all__'
        
    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get('product')
        quantity = cleaned_data.get('quantity')
        
        if product and quantity:
            if quantity > product.stock:
                raise forms.ValidationError(
                    f'Недостаточно товара на складе. '
                    f'Запрошено: {quantity}, '
                    f'доступно: {product.stock}.'
                )
        return cleaned_data
    
class OrderItemInLineFormset(forms.BaseInlineFormSet):
    def clean(self):
        super().clean()
        product_quantities = {}
        
        for form in self.forms:
            if not form.cleaned_data or form.cleaned_data.get('DELETE'):
                continue
            product = form.cleaned_data.get('product')
            quantity = form.cleaned_data.get('quantity')
            
            if product and quantity:
                pid = product.id
                if pid in product_quantities:
                    raise forms.ValidationError(
                        f'Товар {product.name} добавлен дважды '
                        f'Измените количество в одной строке. '
                    )
                product_quantities[pid] = quantity
                
                if quantity > product.stock:
                    raise forms.ValidationError(
                    f'Недостаточно товара "{product.name}". '
                    f'Запрошено: {quantity}, '
                    f'доступно: {product.stock}.'   
                    )
    
    

class OrderItemInLine(admin.TabularInline):
    model = OrderItem
    formset = OrderItemInLineFormset
    extra = 1
    readonly_fields = ['get_product_info']
    can_delete = True
    show_change_link = False
    
    def get_formset(self, request, obj=None, **kwargs):
        formset = super().get_formset(request, obj, **kwargs)
        product_field = formset.form.base_fields.get('product')
        if product_field:
            product_field.widget.can_change_related = False
            product_field.widget.can_add_related = False
        return formset
    
    def get_product_info(self, obj):
        if obj.product_id:
            return f'Цена: {obj.product.price} ₽ | На складе: {obj.product.stock} шт.'
        return '-'
    
    get_product_info.short_description = 'Информация о товаре'
    

    
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'status', 'created_at', 'get_total_price']
    list_filter = ['status']
    search_fields = ['customer__username']
    ordering = ['-created_at']
    inlines = [OrderItemInLine]
    readonly_fields = ['created_at', 'updated_at']
    
    
    