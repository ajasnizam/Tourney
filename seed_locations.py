import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "turf.settings")
django.setup()

from tapp.models import District, Locations

kerala_locations = {
    "Ernakulam": ["Edappally", "Kakkanad", "Kaloor", "Vyttila", "Aluva"],
    "Thrissur": ["Punkunnam", "Guruvayur", "Ollur", "Kodakara"],
    "Kozhikode": ["Feroke", "Kunnamangalam", "Mavoor", "Ramanattukara"],
    "Thiruvananthapuram": ["Kazhakkoottam", "Pattom", "Kowdiar", "Neyyattinkara"],
    "Kannur": ["Thalassery", "Taliparamba", "Payyannur"],
    "Kottayam": ["Ettumanoor", "Pala", "Changanassery"],
    "Alappuzha": ["Cherthala", "Haripad", "Kayamkulam"],
    "Kollam": ["Karunagappally", "Paravur", "Punalur"],
    "Palakkad": ["Ottapalam", "Mannarkkad", "Pattambi"],
    "Malappuram": ["Manjeri", "Perinthalmanna", "Tirur"],
    "Pathanamthitta": ["Adoor", "Konni", "Thiruvalla"],
    "Idukki": ["Thodupuzha", "Munnar", "Kattappana"],
    "Wayanad": ["Kalpetta", "Sulthan Bathery", "Mananthavady"],
    "Kasaragod": ["Kanhangad", "Uppala", "Nileshwar"]
}

for district_name, location_list in kerala_locations.items():
    try:
        district = District.objects.get(district=district_name)

        for location_name in location_list:
            Locations.objects.get_or_create(
                district=district,
                location=location_name
            )

        print(f"Added locations for {district_name}")

    except District.DoesNotExist:
        print(f"District '{district_name}' not found. Add it first.")

print("Done!")