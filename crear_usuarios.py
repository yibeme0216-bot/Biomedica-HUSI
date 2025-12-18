import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_biomedica.settings')
django.setup()

from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from rondas.models import RoundEntry, DailySurgeryRecord

print("="*60)
print("CREANDO USUARIOS Y PERMISOS - SISTEMA DE RONDAS BIOMEDICAS")
print("="*60)
print()

# Limpiar usuarios existentes
User.objects.all().delete()
print("✓ Usuarios antiguos eliminados")

# Crear grupos
Group.objects.all().delete()
grupo_admin, _ = Group.objects.get_or_create(name='Administradores')
grupo_tecnologos, _ = Group.objects.get_or_create(name='Tecnólogos')
print("✓ Grupos creados: Administradores, Tecnólogos")

# Permisos para administradores (todos los permisos incluyendo delete y export)
ct_round = ContentType.objects.get_for_model(RoundEntry)
ct_surgery = ContentType.objects.get_for_model(DailySurgeryRecord)

# Todos los permisos para administradores (add, change, delete, view)
permisos_admin = Permission.objects.filter(content_type__in=[ct_round, ct_surgery])
grupo_admin.permissions.set(permisos_admin)
print("✓ Permisos asignados a Administradores (editar, eliminar, exportar)")

# Permisos para tecnólogos (solo agregar y ver)
permisos_tecnologos = Permission.objects.filter(
    content_type__in=[ct_round, ct_surgery],
    codename__in=['add_roundentry', 'view_roundentry', 'add_dailysurgeryrecord', 'view_dailysurgeryrecord']
)
grupo_tecnologos.permissions.set(permisos_tecnologos)
print("✓ Permisos asignados a Tecnólogos (solo registrar y ver)")
print()

# Crear superusuarios (administradores)
print("CREANDO ADMINISTRADORES:")
print("-" * 60)

admin1 = User.objects.create_superuser(
    username='administrador1',
    email='admin1@husi.org.co',
    password='Husi2025+',
    first_name='Administrador',
    last_name='Uno'
)
admin1.groups.add(grupo_admin)
print(f"✓ {admin1.username} | Contraseña: Husi2025+")

admin2 = User.objects.create_superuser(
    username='administrador2',
    email='admin2@husi.org.co',
    password='Husi2025+',
    first_name='Administrador',
    last_name='Dos'
)
admin2.groups.add(grupo_admin)
print(f"✓ {admin2.username} | Contraseña: Husi2025+")

print()
print("CREANDO TECNÓLOGOS:")
print("-" * 60)

tecnologos = [
    ('biomedico1', 'Biomédico', 'Uno', 'biomedico1@husi.org.co'),
    ('biomedico2', 'Biomédico', 'Dos', 'biomedico2@husi.org.co'),
    ('biomedico3', 'Biomédico', 'Tres', 'biomedico3@husi.org.co'),
    ('biomedico4', 'Biomédico', 'Cuatro', 'biomedico4@husi.org.co'),
]

for username, first_name, last_name, email in tecnologos:
    user = User.objects.create_user(
        username=username,
        email=email,
        password='bio123',
        first_name=first_name,
        last_name=last_name,
        is_staff=True
    )
    user.groups.add(grupo_tecnologos)
    print(f"✓ {username} | Contraseña: bio123")

print()
print("="*60)
print("RESUMEN DE USUARIOS CREADOS:")
print("="*60)
print()
print("ADMINISTRADORES (Acceso completo - pueden editar, eliminar y exportar):")
print("  • administrador1 / Husi2025+")
print("  • administrador2 / Husi2025+")
print()
print("TECNÓLOGOS BIOMÉDICOS (Solo registro de rondas):")
print("  • biomedico1 / bio123")
print("  • biomedico2 / bio123")
print("  • biomedico3 / bio123")
print("  • biomedico4 / bio123")
print()
print("="*60)
print("✓ USUARIOS CREADOS EXITOSAMENTE")
print("="*60)
