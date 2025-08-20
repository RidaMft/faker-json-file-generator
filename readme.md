
# JSON Generator with Faker

This Python script generates synthetic JSON files of a specified size using the [Faker](https://faker.readthedocs.io/en/master/) library. It is useful for testing APIs, data pipelines, or storage systems with realistic-looking data.

## Features
- Generates JSON files with fake user data
- Allows specification of target file size in megabytes
- Logs progress during generation

## Requirements
- Python 3.x
- Faker library

Install dependencies:
```bash
pip install faker
```

## Usage
Run the script to generate multiple JSON files:
```bash
python generate_fake_json.py
```

You can modify the script to change the target sizes or output filenames.

## Output
The script will generate the following files:
- `fake_data_25MB.json`
- `fake_data_50MB.json`
- `fake_data_70MB.json`
- `fake_data_90MB.json`
- `fake_data_100MB.json`

Each file contains a list of fake records with fields like name, address, email, company, job, and text.

## License
This project is licensed under the MIT License.
