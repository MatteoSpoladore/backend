from rest_framework import serializers
from .models import *


class SuperMarketSalesSerializer(serializers.ModelSerializer):
    gender = serializers.SlugRelatedField(
        queryset=Gender.objects.all(), slug_field="nome"
    )
    country = serializers.SlugRelatedField(
        queryset=Country.objects.all(), slug_field="nome"
    )
    customer_type = serializers.SlugRelatedField(
        queryset=CustomerType.objects.all(), slug_field="nome"
    )
    branche = serializers.SlugRelatedField(
        queryset=Branche.objects.all(), slug_field="nome"
    )
    payment = serializers.SlugRelatedField(
        queryset=Payment.objects.all(), slug_field="nome"
    )

    class Meta:
        model = SuperMarketSales
        fields = "__all__"
        # (
        #     "id",
        #     "unit_price",
        #     "quantity",
        #     "date",
        #     "country",
        #     "gender",
        #     "customer_type",
        #     "branche",
        #     "product_line",
        #     "payment",
        # )


class BrancheDataSerializer(serializers.Serializer):
    id = serializers.IntegerField(source="branche")
    label = serializers.CharField(source="branche__nome")
    value = serializers.IntegerField(source="quantity")
    percentage = serializers.DecimalField(max_digits=10, decimal_places=2)
