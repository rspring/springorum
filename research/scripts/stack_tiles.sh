# x=49 y=38
cd tiles

for y in {0..38}
do
  convert $(for x in {0..49}; do echo ${x}_${y}.jpg; done) +append row_${y}.jpg
done

convert $(for y in {0..38}; do echo row_${y}.jpg; done) -append full_map.jpg
