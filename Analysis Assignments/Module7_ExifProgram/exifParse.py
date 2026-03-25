import sys
from pathlib import Path
from exif import Image

if len(sys.argv) != 2:
    print("Error! - No Image File Specified!")
    sys.exit(1)

filename = sys.argv[1]
file_path = Path(filename)

if not file_path.is_file():
    print("Error! - File Not Found!")
    sys.exit(1)

print(f"Source File: {file_path}")

with open(file_path, 'rb') as image_file:
    my_image = Image(image_file)

# print(my_image.list_all())
print(f"Make: {my_image.make}")
print(f"Model: {my_image.model}")
print(f"Original Date/Time: {my_image.datetime_original}")
print(f"Latitude: {int(my_image.gps_latitude[0]) if my_image.gps_latitude_ref == 'N' else int(-my_image.gps_latitude[0])} degrees, {my_image.gps_latitude[1]} minutes, {my_image.gps_latitude[2]} seconds")
print(f"Longitude: {int(my_image.gps_longitude[0]) if my_image.gps_longitude_ref == 'E' else int(-my_image.gps_longitude[0])} degrees, {my_image.gps_longitude[1]} minutes, {my_image.gps_longitude[2]} seconds")
