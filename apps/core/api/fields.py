from rest_framework import serializers


class NullableCharField(serializers.CharField):
    def to_internal_value(self, data):
        value = super().to_internal_value(data)
        if value == "":
            return None
        return value
