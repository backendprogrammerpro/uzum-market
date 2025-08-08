# orders/serializers.py
from rest_framework import serializers
from .models import Order, OrderItem
from tovarlar.models import products

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = ['id', 'user', 'created_at', 'updated_at', 'total_price', 'total_item', 'items']
        read_only_fields = ['id', 'created_at', 'updated_at', 'total_price', 'total_item']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        order = Order.objects.create(**validated_data)
        for item_data in items_data:
            OrderItem.objects.create(order=order, **item_data)
        order.update_totals()
        return order
