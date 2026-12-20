"""Owner-only local report. No customer details or communications are exported."""
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','settings')
import django
django.setup()
from django.db.models import Count,Sum
from desk.models import Repair,Payment,Estimate,PurchaseOrder
from decimal import Decimal

def report():
    for row in Repair.objects.values('model').annotate(n=Count('id')).order_by('-n'):
        print(row['model'],row['n'],'tickets')
    totals={row['kind']:row['total'] for row in Payment.objects.values('kind').annotate(total=Sum('amount'))}
    print('Cash received less refunds TT$',totals.get('Payment',0)+totals.get('Deposit',0)-totals.get('Refund',0))
    print('Open orders',PurchaseOrder.objects.filter(state__in=['Ordered','In transit']).count())
    projected=Decimal('0')
    for ticket in Repair.objects.filter(status='Completed'):
        quote=Estimate.objects.filter(repair=ticket).order_by('-pk').first()
        if quote: projected+=quote.contribution
    print('Estimated contribution TT$ (latest quote per completed ticket, before overhead)',projected)

if __name__=='__main__': report()
