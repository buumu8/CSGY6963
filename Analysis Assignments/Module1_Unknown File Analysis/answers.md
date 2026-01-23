# Unknown File Analysis

## File 1

- file type: JPEG
- md5sum: 74d0cb24b0cf851a26fec5ca7a13a658
- sha1sum: c3ce322dc9be813e2295ac9bf1ff78b8d3c45715
- sha256sum: 03e3ef3c1e28b16889b6e254f2489834782ef598d2e1847d389bef3a
- Date/Time Original: 2012-02-08_12:05:14
- ExifTool Version Number: 13.36
- GPS Position: 29 deg 56' 57.60" N, 90 deg 4' 40.20" W (New Orleans, Louisiana, USA)
- Camera Model Name : iPhone 4S
- `hexdump -C -n 4 file1` => ff d8 ff e1 => JPEG magic numbers (Big Endian)
- `tail -c 2 file1 | od -t x1 -A n | tr -d ' \n'` => ffd9 or
- `hexdump -v -e '1/1 "%02x "' file1 | tail` => ff d9
- `hexdump -C file1`

## File 2

- md5sum: ba40e87d313c74259283f0b0d44d3fac
- sha1sum: e7393441a94eb2228fdfcc6634a4fdda57f89db3
- sha256sum: 0bcae45aadf25d7ff56916c5129140ef8e395f9a431c7ae351702f2e94e20c2a
- Date/Time Original : 2018-06-16_12:27:21
- GPS Position : 50 deg 44' 59.05" N, 19 deg 16' 26.45" E (Poland)
- GPS Altitude : 368.1 m Above Sea Level
- GPS Img Direction Ref : True North
- GPS Img Direction : 114.035461 (East-Southeast)
