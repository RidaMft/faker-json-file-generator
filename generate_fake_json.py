from faker import Faker
import json
import os

fake = Faker()

def generate_fake_record():
    return {
        "name": fake.name(),
        "address": fake.address(),
        "email": fake.email(),
        "phone_number": fake.phone_number(),
        "company": fake.company(),
        "job": fake.job(),
        "text": fake.text(max_nb_chars=200)
    }

def generate_json_file(target_size_mb, output_filename):
    target_size_bytes = target_size_mb * 1024 * 1024
    records = []
    record_count = 0

    print(f"Démarrage de la génération du fichier JSON de {target_size_mb} Mo...")

    while True:
        records.append(generate_fake_record())
        record_count += 1

        if record_count % 100 == 0:
            json_data = json.dumps(records, indent=2)
            current_size = len(json_data.encode('utf-8'))
            print(f"→ {record_count} enregistrements générés, taille actuelle : {current_size / (1024 * 1024):.2f} Mo")

            if current_size >= target_size_bytes:
                break

    with open(output_filename, 'w', encoding='utf-8') as f:
        f.write(json_data)

    actual_size = os.path.getsize(output_filename) / (1024 * 1024)
    print(f"✅ Fichier JSON généré : {output_filename} ({actual_size:.2f} Mo, {record_count} enregistrements)")



generate_json_file(25, "fake_data_25MB.json")
generate_json_file(50, "fake_data_50MB.json")
generate_json_file(70, "fake_data_70MB.json")
generate_json_file(90, "fake_data_90MB.json")
generate_json_file(100, "fake_data_100MB.json")
