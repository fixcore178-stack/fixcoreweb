from django.test import TestCase,Client
from django.contrib.auth.models import User
from decimal import Decimal
from .models import Estimate,Customer,Repair,ValidationError,m,Part,Supplier
from .admin import Catalogue
from tablib import Dataset

class DeskTests(TestCase):
    def test_private(self):
        self.assertEqual(self.client.get('/desk/repair/').status_code,302)
        staff=User.objects.create(username='viewer',is_staff=True)
        self.client.force_login(staff)
        self.assertEqual(self.client.get('/desk/repair/').status_code,403)
        self.assertEqual(Client(enforce_csrf_checks=True).post('/login/',{}).status_code,403)
    def test_floor(self):
        data={f.name:Decimal(0) for f in Estimate._meta.fields if isinstance(f,m.DecimalField)}
        data.update(purchase=Decimal(10),fx=Decimal(7),freight=Decimal(10),minimum_labour=Decimal(20),margin_percent=Decimal(20),price=Decimal(124))
        row=Estimate(**data)
        self.assertEqual(row.floor,125)
        with self.assertRaises(ValidationError): row.clean()
        row.price=Decimal(125)
        row.clean()
    def test_import(self):
        supplier=Supplier.objects.create(name='Test')
        data=Dataset(headers=['supplier','sku','name','manufacturer','model','category','quality','currency','purchase','supplier_availability'])
        data.append([supplier.pk,'TEST','Screen','Example','A','Display','Example','USD','10','Check'])
        for _ in range(2): Catalogue().import_data(data,raise_errors=True)
        self.assertEqual(Part.objects.count(),1)
        for fmt in ['csv','xlsx']:
            self.assertTrue(Catalogue().export().export(fmt))
    def test_owner(self):
        user=User.objects.create(username='owner',is_staff=True,is_superuser=True)
        self.client.force_login(user)
        for name in ['repair','part','estimate','payment','warranty','movement','check']:
            self.assertEqual(self.client.get('/desk/'+name+'/').status_code,200)
    def test_supplier_stock_is_not_local(self):
        from .models import Movement
        part=Part.objects.create(supplier=Supplier.objects.create(name='Test'),sku='A',purchase=1,supplier_availability='Available')
        row=Movement(part=part,reason='Use available',quantity=1)
        with self.assertRaises(ValidationError): row.clean()
        Movement.objects.create(part=part,reason='Receive',quantity=1)
        row.clean()
