import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "turf.settings")
django.setup()

from tapp.models import (
    District,
    Locations,
    Turf,
    Login,
    AccountRole,
    ApprovalStatus,
)

turfs = [
    ("Champions Turf", "Ernakulam", "Kakkanad"),
    ("Goal Zone Arena", "Ernakulam", "Edappally"),
    ("Green Field Sports Hub", "Ernakulam", "Vyttila"),
    ("Victory Football Turf", "Thrissur", "Punkunnam"),
    ("Elite Sports Arena", "Thrissur", "Guruvayur"),
    ("Kickoff Turf", "Kozhikode", "Feroke"),
    ("Soccer Point", "Kozhikode", "Kunnamangalam"),
    ("Royal Turf", "Thiruvananthapuram", "Kazhakkoottam"),
    ("PlayMax Arena", "Thiruvananthapuram", "Pattom"),
    ("Malabar Football Hub", "Kannur", "Thalassery"),
    ("Turf Masters", "Kottayam", "Ettumanoor"),
    ("Pro Kick Arena", "Palakkad", "Ottapalam"),
    ("Sky Sports Turf", "Malappuram", "Manjeri"),
    ("United Football Arena", "Alappuzha", "Cherthala"),
    ("Arena 7s", "Kollam", "Karunagappally"),
]

for i, (name, district_name, location_name) in enumerate(turfs, start=1):

    district = District.objects.get(district=district_name)
    location = Locations.objects.get(
        district=district,
        location=location_name
    )

    username = f"turfowner{i}"

    login, _ = Login.objects.get_or_create(
        username=username,
        defaults={
            "password": "owner123",
            "role": AccountRole.TURF,
        },
    )

    Turf.objects.get_or_create(
        turf_name=name,
        defaults={
            "turf_phone": f"9999900{i:03d}",
            "turf_email": f"{username}@tourney.com",
            "turf_address": f"{location_name}, {district_name}",
            "turf_squarefeet": "5000",
            "turf_ownername": f"Owner {i}",
            "district": district,
            "locations": location,
            "login": login,
            "status": ApprovalStatus.APPROVED,
        },
    )

print("Turfs added successfully!")