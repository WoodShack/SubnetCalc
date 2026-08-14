from django.shortcuts import render
from .forms import SubnetForm
from .subnet_logic import calculate_subnet


def index(request):
    result = None
    if request.method == "POST":
        form = SubnetForm(request.POST)
        if form.is_valid():
            ip_address = form.cleaned_data["ip_address"]
            mask_input = form.cleaned_data["mask_input"]
            prefix = SubnetForm.mask_input_to_prefix(mask_input)
            try:
                result = calculate_subnet(ip_address, prefix)
            except ValueError as error:
                form.add_error(None, str(error))
    else:
        form = SubnetForm()

    context = {
        "form": form,
        "result": result,
    }
    return render(request, "calculator/index.html", context)
