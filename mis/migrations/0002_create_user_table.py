
from django.db import migrations


def create_user_table(apps, schema_editor):
    User = apps.get_model('mis', 'User')

    with schema_editor.connection.cursor() as cursor:
        tables = schema_editor.connection.introspection.table_names(cursor)

    if User._meta.db_table not in tables:
        schema_editor.create_model(User)


class Migration(migrations.Migration):

    atomic = False

    dependencies = [
        ('mis', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(
            create_user_table,
            reverse_code=migrations.RunPython.noop
        ),
    ]
