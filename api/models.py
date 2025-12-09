from django.db import models

class Company(models.Model):
    company_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=40)
    location = models.CharField(max_length=40)
    about = models.TextField(null=True, blank=True)
    type = models.CharField(
        max_length=100,
        choices=(
            ('IT', 'IT'),
            ('Non IT', 'Non IT'),
            ('Software', 'Software')
        )
    )
    added_date = models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name + '--' + self.location
    
#employee Model

class Employee(models.Model):
    name=models.CharField(max_length=50)
    email=models.CharField(max_length=50)
    address=models.CharField(max_length=100)
    phone=models.CharField(max_length=15)
    about=models.TextField()
    position=models.CharField(max_length=50,choices=(
        ('Project Manager','PM'),
        ('Backend Developer','BD'),
        ('QA Engineer','QA')
    ))

    company=models.ForeignKey(Company, on_delete=models.CASCADE) 
    
    def __str__(self):
        return self.name + '--' + self.position + '--' + str(self.company)
    