import django_filters
from .models import Employees

class EmployeeFilter(django_filters.FilterSet):
    description = django_filters.CharFilter(field_name='description', lookup_expr='iexact')
    employee_name = django_filters.CharFilter(field_name='employee_name', lookup_expr='icontains')
    # id = django_filters.RangeFilter(field_name='id')
    employee_id = django_filters.CharFilter(field_name='employee_id')

    # employee_id with range
    id_min = django_filters.CharFilter(method='filter_by_id_range', label='From Employee Id')
    id_max = django_filters.CharFilter(method='filter_by_id_range', label='To employee Id')
    class Meta:
        model = Employees
        fields = ['description','employee_name','employee_id', 'id_min', 'id_max']      # pass 'id' inside the list if need filter with id
    def filter_by_id_range(self, queryset, name, value):
        if name == 'id_min':
            return queryset.filter(employee_id__gte=value)
        elif name == 'id_max':
            return queryset.filter(employee_id__lte=value)
        return queryset