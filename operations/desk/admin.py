from django.contrib import admin
from django.db.models import Sum
from django.utils.html import format_html
from django.http import HttpResponse
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from import_export.formats.base_formats import CSV,XLSX
from .models import Customer,Repair,Communication,Appointment,Payment,Check,Warranty,Estimate,Supplier,Part,Movement,ServicePrice,PurchaseOrder

class Catalogue(resources.ModelResource):
    class Meta:
        model=Part
        import_id_fields=('supplier','sku')
        exclude=('id',)
        clean_model_instances=True
        skip_unchanged=True

@admin.register(Part)
class Parts(ImportExportModelAdmin):
    resource_classes=[Catalogue]
    formats=[CSV,XLSX]
    list_display=('sku','name','model','supplier','supplier_availability','available','reserved','low_stock')
    search_fields=('name','sku','model')
    def has_import_permission(self,request):
        return request.user.is_superuser
    def total(self,obj,*reasons):
        return obj.movement_set.filter(reason__in=reasons).aggregate(total=Sum('quantity'))['total'] or 0
    def available(self,obj):
        return self.total(obj,'Receive','Release')-self.total(obj,'Reserve','Use available','Damage','Warranty return')
    def reserved(self,obj):
        return self.total(obj,'Reserve')-self.total(obj,'Use reserved','Release')
    @admin.display(boolean=True)
    def low_stock(self,obj): return self.available(obj)<=obj.reorder_at

@admin.register(Repair)
class Tickets(admin.ModelAdmin):
    list_display=('reference','customer','model','status','updated')
    list_filter=('status','model')
    search_fields=('customer__name','reference','model')
    readonly_fields=('reference','updated')

def document(title,item,amount,detail):
    return HttpResponse(format_html('<!doctype html><title>FixCore Tech</title><main style="font:16px system-ui;margin:8%"><h1>FixCore Tech</h1><h2>{} #{}</h2><p>{}</p><p>{}</p><p>{}</p><h3>{}</h3></main>',title,item.pk,item.repair.customer,item.repair,detail,amount))

@admin.action(description='Print selected receipt')
def receipt(admin_instance,request,queryset):
    if queryset.count()==1:
        x=queryset.get()
        return document('Receipt',x,f'TT${x.amount}',f'{x.receipt} · {x.kind} · {x.date}')

@admin.action(description='Print selected invoice')
def invoice(admin_instance,request,queryset):
    if queryset.count()==1:
        x=queryset.get()
        return document('Invoice',x,f'Total TT${x.price}','Device repair · amounts before deposits or payments')

@admin.action(description='Print warranty')
def warranty(admin_instance,request,queryset):
    if queryset.count()==1:
        x=queryset.get()
        return document('Warranty',x,f'{x.days} days from {x.starts}',x.coverage)

@admin.register(Estimate)
class Quotes(admin.ModelAdmin):
    list_display=('repair','landed','price','contribution','floor','valid_until')
    actions=[invoice]
    def has_change_permission(self,request,obj=None): return request.user.is_superuser
    def has_add_permission(self,request): return request.user.is_superuser

@admin.register(Payment)
class Payments(admin.ModelAdmin):
    list_display=('date','repair','kind','amount','receipt')
    actions=[receipt]

@admin.register(Warranty)
class Warranties(admin.ModelAdmin):
    actions=[warranty]
    list_display=('repair','starts','days')

for model in [Customer,Communication,Appointment,Check,Supplier,ServicePrice,PurchaseOrder]:
    admin.site.register(model,type(model.__name__+'Admin',(admin.ModelAdmin,),{'list_display':tuple(f.name for f in model._meta.fields if f.get_internal_type()!='TextField')}))

@admin.register(Movement)
class History(admin.ModelAdmin):
    list_display=('date','part','repair','quantity','reason')
    def has_change_permission(self,request,obj=None): return False
    def has_delete_permission(self,request,obj=None): return False
