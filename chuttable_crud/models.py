from django.db import models
from django.contrib.postgres.fields import ArrayField


class Chuttable(models.Model):
    chuttable = models.BooleanField(default=False)

    sdp_brut = ArrayField(
        models.CharField(max_length=255, null=True, blank=True),
        size=2,
        null=True,
        blank=True,
        default=None
    )

    sdp_minus_25 = ArrayField(
        models.CharField(max_length=255, null=True, blank=True),
        size=2,
        null=True,
        blank=True,
        default=None
    )

    shab = ArrayField(
        models.CharField(max_length=255, null=True, blank=True),
        size=2,
        null=True,
        blank=True,
        default=None
    )

    stationnement = ArrayField(
        models.CharField(max_length=255, null=True, blank=True),
        size=2,
        null=True,
        blank=True,
        default=None
    )

    class Meta:
        db_table = 'chuttable_crud_chuttable'
        ordering = ['id']

    def __str__(self):
        return f"Chuttable {self.id} - {self.chuttable}"
