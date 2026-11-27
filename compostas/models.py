from django.db import models

class Consejo(models.Model):
    titulo = models.CharField(max_length=120)
    contenido = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-fecha_creacion"]
        verbose_name = "Consejo"
        verbose_name_plural = "Consejos"

    def __str__(self):
        return self.titulo
