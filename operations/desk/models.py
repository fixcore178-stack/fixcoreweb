from decimal import Decimal, ROUND_CEILING
from uuid import uuid4
from django.db import models as m
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError

def money(**kwargs):
    return m.DecimalField(max_digits=12,decimal_places=2,validators=[MinValueValidator(0)],**kwargs)

def choice(labels):
    return m.CharField(max_length=64,choices=[(x,x) for x in labels.split('|')])

def link(model,**kwargs):
    return m.ForeignKey(model,on_delete=m.PROTECT,**kwargs)

class Customer(m.Model):
    name=m.CharField(max_length=120)
    phone=m.CharField(max_length=25)
    def __str__(self): return self.name

class Repair(m.Model):
    reference=m.UUIDField(default=uuid4,unique=True,editable=False)
    customer=link(Customer)
    model=m.CharField(max_length=140)
    issue=m.TextField()
    status=choice('Received|Awaiting diagnosis|Diagnosed|Quoted|Awaiting approval|Awaiting deposit|Parts ordered|Awaiting parts|Repairing|Testing|Ready|Completed|Warranty claim')
    updated=m.DateTimeField(auto_now=True)
    completion_window=m.CharField(max_length=120,blank=True)
    internal=m.TextField(blank=True)
    customer_summary=m.TextField(blank=True)
    def __str__(self): return f'{self.model} / {self.reference}'

class Appointment(m.Model):
    repair=link(Repair)
    start=m.DateTimeField()
    confirmed=m.BooleanField(default=False)

class Communication(m.Model):
    repair=link(Repair)
    date=m.DateTimeField(auto_now_add=True)
    channel=choice('WhatsApp|Phone|Email|In person')
    summary=m.TextField()

class Check(m.Model):
    repair=link(Repair)
    stage=choice('Before|After')
    test=choice('Display|Touch|Charging|Battery|Cameras|Speakers|Mic|Buttons|Wi-Fi|Bluetooth|Cellular|Biometrics|Condition|Power|Boot')
    result=choice('Pass|Fail|Unable to test|Not applicable')
    notes=m.TextField(blank=True)

class Supplier(m.Model):
    name=m.CharField(max_length=140,unique=True)
    def __str__(self): return self.name

class Part(m.Model):
    supplier=link(Supplier)
    sku=m.CharField(max_length=100)
    name=m.CharField(max_length=180)
    manufacturer=m.CharField(max_length=80)
    model=m.CharField(max_length=180)
    category=m.CharField(max_length=80)
    quality=m.CharField(max_length=80)
    image=m.URLField(blank=True)
    currency=m.CharField(max_length=3)
    purchase=money()
    weight_g=m.PositiveIntegerField(null=True,blank=True)
    dimensions_mm=m.CharField(max_length=80,blank=True)
    supplier_availability=m.CharField(max_length=80)
    reorder_at=m.PositiveIntegerField(default=0)
    class Meta:
        unique_together=[('supplier','sku')]
    def __str__(self): return f'{self.sku} / {self.name}'

class PurchaseOrder(m.Model):
    part=link(Part)
    repair=link(Repair,null=True,blank=True)
    quantity=m.PositiveIntegerField(validators=[MinValueValidator(1)])
    state=choice('Draft|Ordered|In transit|Received|Cancelled')
    ordered=m.DateField()

class Movement(m.Model):
    part=link(Part)
    repair=link(Repair,null=True,blank=True)
    date=m.DateTimeField(auto_now_add=True)
    reason=choice('Receive|Reserve|Release|Use available|Use reserved|Damage|Warranty return')
    quantity=m.PositiveIntegerField(validators=[MinValueValidator(1)])

    def clean(self):
        if not self.part_id or not self.quantity: return
        def count(*reasons,**filters):
            return Movement.objects.filter(part_id=self.part_id,reason__in=reasons,**filters).exclude(pk=self.pk).aggregate(n=m.Sum('quantity'))['n'] or 0
        if self.reason in ['Reserve','Use reserved','Release'] and not self.repair_id:
            raise ValidationError('Choose the associated repair.')
        if self.reason in ['Release','Use reserved']:
            reserved=count('Reserve',repair_id=self.repair_id)-count('Use reserved','Release',repair_id=self.repair_id)
            if reserved<self.quantity: raise ValidationError('Insufficient quantity reserved for this repair.')
        if self.reason in ['Reserve','Use available','Damage','Warranty return']:
            available=count('Receive','Release')-count('Reserve','Use available','Damage','Warranty return')
            if available<self.quantity: raise ValidationError('Insufficient local stock. Receiving a supplier order requires a Receive entry.')

class Estimate(m.Model):
    repair=link(Repair)
    part=link(Part,null=True,blank=True)
    # Snapshot per-job costs so catalogue changes never rewrite historical quotes.
    purchase=money(help_text='Total supplier cost in source currency. Enter 0 for labour only.')
    fx=m.DecimalField(max_digits=12,decimal_places=5,validators=[MinValueValidator(Decimal('0.00001'))])
    for key in 'domestic freight insurance duty taxes brokerage handling other_import labour minimum_labour consumables fees reserve other_direct'.split():
        locals()[key]=money(help_text='Allocated TT dollars. Enter zero if not applicable.')
    del key
    margin_percent=m.DecimalField(max_digits=5,decimal_places=2,validators=[MinValueValidator(0),MaxValueValidator(99)])
    price=money()
    valid_until=m.DateField()
    exception_reason=m.TextField(blank=True,help_text='Explicit owner approval required for below-floor quotes.')
    @property
    def landed(self):
        return (self.purchase*self.fx+self.domestic+self.freight+self.insurance+self.duty+self.taxes+self.brokerage+self.handling+self.other_import).quantize(Decimal('.01'),rounding=ROUND_CEILING)
    @property
    def cost(self): return self.landed+self.labour+self.consumables+self.fees+self.reserve+self.other_direct
    @property
    def contribution(self): return self.price-self.cost
    @property
    def floor(self):
        return ((self.cost+max(0,self.minimum_labour-self.labour))/(1-self.margin_percent/Decimal(100))).quantize(Decimal('.01'),rounding=ROUND_CEILING)
    def clean(self):
        if any(getattr(self,f.name) is None for f in self._meta.fields if isinstance(f,m.DecimalField)): return
        if self.margin_percent<100 and self.price<self.floor and not self.exception_reason.strip():
            raise ValidationError(f'Below minimum TT${self.floor}. Increase price or record owner approval.')

class Payment(m.Model):
    repair=link(Repair)
    kind=choice('Deposit|Payment|Refund')
    amount=money()
    date=m.DateField()
    receipt=m.CharField(max_length=80,unique=True)

class Warranty(m.Model):
    repair=link(Repair)
    starts=m.DateField()
    days=m.PositiveIntegerField(default=7)
    coverage=m.TextField(default='Faulty parts fitted by FixCore. Excludes breakage and deliberate damage.')
    claim=m.TextField(blank=True)

class ServicePrice(m.Model):
    service=m.CharField(max_length=160)
    part=link(Part,null=True,blank=True)
    from_ttd=money()
    labour=money()
    availability=m.CharField(max_length=100)
    turnaround=m.CharField(max_length=100)
    warranty_days=m.PositiveIntegerField(default=7)
