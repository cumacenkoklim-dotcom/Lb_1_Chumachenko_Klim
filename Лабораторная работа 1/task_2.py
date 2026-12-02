# TODO Найдите количество книг, которое можно разместить на дискете
size_disk = 1.44
pages = 100
lines = 50
symbols = 25
bytes_per_symbol = 4
disk_bytes = size_disk * 1024 * 1024
book_bytes = pages * lines * symbols * bytes_per_symbol
book_count = int(disk_bytes // book_bytes)
print("Количество книг, помещающихся на дискету:",book_count)
