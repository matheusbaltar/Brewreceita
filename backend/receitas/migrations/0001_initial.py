import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = [
        ("estilos", "0001_initial"),
    ]
    operations = [
        migrations.CreateModel(
            name="Receita",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True)),
                ("nome", models.CharField(max_length=150)),
                ("ibu", models.FloatField(null=True, blank=True)),
                ("abv", models.FloatField(null=True, blank=True)),
                ("malte", models.CharField(max_length=150)),
                ("lupulo", models.CharField(max_length=150)),
                ("fermento", models.CharField(max_length=150)),
                ("estilo", models.ForeignKey(
                    blank=True, null=True,
                    on_delete=django.db.models.deletion.SET_NULL,
                    related_name="receitas",
                    to="estilos.estiloCerveja",
                )),
            ],
            options={"verbose_name": "Receita", "verbose_name_plural": "Receitas"},
        ),
    ]
