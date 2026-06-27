from django.views.generic import ListView, CreateView,DetailView
from django.urls import reverse_lazy
from .models import Product


class ProductListView(ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'
    paginate_by = 3  

    def get_queryset(self):
        queryset = Product.objects.all().order_by('-created_at')

        q = self.request.GET.get('q', '')
        if q:
            queryset = queryset.filter(title__icontains=q)

       
        category_filter = self.request.GET.get('category', '')
        if category_filter:
            queryset = queryset.filter(category=category_filter)

        sort = self.request.GET.get('sort', '')
        if sort == 'price_low':
            queryset = queryset.order_by('price')
        elif sort == 'price_high':
            queryset = queryset.order_by('-price')

        return queryset


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Product.objects.values_list('category', flat=True).distinct()
        context['q'] = self.request.GET.get('q', '')
        context['category_filter'] = self.request.GET.get('category', '')
        context['sort'] = self.request.GET.get('sort', '')
        return context




class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'

class ProductCreateView(CreateView):
    model = Product
    fields = ['title', 'description', 'price', 'category', 'image'] 
    template_name = 'products/product_form.html'
    success_url = reverse_lazy('product_list')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for field in form.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
        return form