from django.shortcuts import render


def home(request):
    context = {
        "company_name": "Company Portal",
        "welcome_message": "Welcome to Company Employee Portal",
    }
    return render(request, "employees/home.html", context)


def about(request):
    context = {
        "company_info": "We are a technology-driven company focused on building "
        "reliable and scalable web applications for our clients.",
        "tech_stack": ["Python", "Django", "HTML", "CSS", "Git"],
        "team": [
            {"name": "Asha Rao", "role": "Project Lead"},
            {"name": "Vikram Singh", "role": "Backend Developer"},
            {"name": "Meera Nair", "role": "Frontend Developer"},
        ],
    }
    return render(request, "employees/about.html", context)


def contact(request):
    context = {
        "email": "contact@companyportal.com",
        "phone": "+91-98765-43210",
        "address": "123 Tech Park, Hyderabad, Telangana, India",
    }
    return render(request, "employees/contact.html", context)
