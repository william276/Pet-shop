from django.contrib import admin

from .models import Agendamento, Cliente, Pet, Servico

admin.site.register(Cliente)
admin.site.register(Pet)
admin.site.register(Servico)
admin.site.register(Agendamento)
