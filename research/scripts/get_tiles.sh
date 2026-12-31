mkdir -p tiles
cd tiles

#     https://storage.googleapis.com/raremaps/img/dzi/img_64546op_files/14/36_19.jpg

BASE="https://storage.googleapis.com/raremaps/img/dzi/img_64546op_files/14"


# x=49 y=38

for x in {0..49}; do
  for y in {31..38}; do
    url="${BASE}/${x}_${y}.jpg"
    file="${x}_${y}.jpg"

    # Get status code first (no download yet)
    code=$(curl -s -o /dev/null -w "%{http_code}" "$url")
    printf "%s %s\n" "$code" "$file"

    # Only download if it's 200
    if [ "$code" = "200" ]; then
      curl -sS -L -o "$file" "$url"
    fi
  done
done
