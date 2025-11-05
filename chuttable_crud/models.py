from django.db import models
from django.contrib.postgres.fields import ArrayField


class Chuttable(models.Model):
    chuttable = models.BooleanField(default=False)
    sdp_brut = ArrayField(models.CharField(max_length=255), size=2, blank=True, default=list)
    sdp_minus_25 = ArrayField(models.CharField(max_length=255), size=2, blank=True, default=list)
    shab = ArrayField(models.CharField(max_length=255), size=2, blank=True, default=list)
    stationnement = ArrayField(models.CharField(max_length=255), size=2, blank=True, default=list)

    class Meta:
        db_table = 'chuttable_crud_chuttable'
        ordering = ['id']

    def __str__(self):
        return f"Chuttable {self.id} - {self.chuttable}"
