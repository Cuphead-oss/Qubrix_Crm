from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class CustomEnquiry(models.Model):
    Phone_No=models.CharField(max_length=10)
    Name=models.CharField(max_length=150)
    email=models.EmailField()
    enq=models.TextField()
    submitted_on=models.DateTimeField()

    class Meta:
        managed=False
        db_table='api_enquiry'

class EnquiryStatus(models.Model):
    STATUS_CHOICES=[
        ('UNASSIGNED','Unassigned'),
        ('ASSIGNED','Assigned'),
        ('PENDING','Pending')
    ]

    enquiry_models=models.OneToOneField(
        CustomEnquiry,
        on_delete=models.DO_NOTHING,
        related_name='enquiry_status'
    )

    status=models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='UNASSIGNED'
    )

    assigned_to=models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_enquries'
    )

    assigned_by=models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigns'
    )
    class Meta:
        db_table="feeds_EnquiryStatus"

class Finilizer_request(models.Model):
     final_enquiry=models.OneToOneField(
            CustomEnquiry,
            on_delete=models.CASCADE
        )
     handled_by=models.ForeignKey(User,on_delete=models.SET_NULL,null=True)
     STATUS_CHOICES=[
         ('REJECTED','Rejected'),
         ('DROPPED','Dropped'),
         ('CLOSED','Closed')
         ]
     status=models.CharField(
                 max_length=30,
                 choices=STATUS_CHOICES
             )
     reason=models.TextField(blank=True)
     date_time=models.DateTimeField(auto_now_add=True)

class Finalizer(models.Model):
    STATUS_CHOICES=[
    ('REJECTED','Rejected'),
    ('DROPPED','Dropped'),
    ('CLOSED','Closed')
    ]
    final_enquiry=models.OneToOneField(
        CustomEnquiry,
        on_delete=models.DO_NOTHING,
        related_name='perivious_enquires'
    )
    handled_by=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,related_name='my_ended_enquires')
    performed_by=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,related_name='end_enquires')
    status=models.CharField(
            max_length=30,
            choices=STATUS_CHOICES
        )
    reason=models.TextField(blank=True)
    date=models.DateField(auto_now_add=True)
    