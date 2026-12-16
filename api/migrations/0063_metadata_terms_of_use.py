from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0062_alter_product_max_order_area_productupdate'),
    ]

    operations = [
        migrations.AddField(
            model_name='metadata',
            name='terms_of_use',
            field=models.TextField(blank=True, verbose_name='terms_of_use'),
        ),
    ]
