from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="EstiloCerveja",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True)),
                ("nome", models.CharField(max_length=100)),
                ("descricao", models.TextField(blank=True)),
            ],
            options={"verbose_name": "Estilo de Cerveja", "verbose_name_plural": "Estilos de Cerveja"},
        ),
    ]
