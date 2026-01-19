from django.db import models

class studentdetails(models.Model):
    sId = models.IntegerField()
    sName = models.CharField(max_length=25)
    phone = models.CharField(max_length=25)
    email = models.CharField(max_length=25)
    branch = models.CharField(max_length=25)
    section = models.CharField(max_length=25)
    address = models.CharField(max_length=25)
    j_marks = models.FloatField()
    dn_marks = models.FloatField()
    wd_marks = models.FloatField()
    db_marks = models.FloatField()
    p_marks = models.FloatField()
    total = models.FloatField(default=0)
    sAverage = models.FloatField(default=0)
    grade = models.CharField(max_length=2, null=True, blank=True)

    def _str_(self):
        return f'{self.sId}'
    
    def save(self, *args, **kwargs):
        self.total = self.j_marks + self.dn_marks + self.wd_marks + self.db_marks + self.p_marks
        self.sAverage = self.total / 5
        if self.j_marks < 35 or self.db_marks < 35 or self.wd_marks < 35 or self.dn_marks < 35 or self.p_marks < 35:
            self.grade = "F"
        elif self.sAverage >= 90:
            self.grade = "A"
        elif self.sAverage >= 80:
            self.grade = "B"
        elif self.sAverage >= 70:
            self.grade = "C"
        elif self.sAverage >= 60:
            self.grade = "D"
        elif self.sAverage >= 50:
            self.grade = "E"
        else:
            self.grade = "F"
        super().save(*args, **kwargs)
