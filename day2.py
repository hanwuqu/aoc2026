from collections import Counter
day2_string = 'bgoorobbooorrborgovoroggvvgvrrorbgrrrrrbgbbgovbgrrgrrrrovgbrrorrgbrrbvbogvrorggbbbvbogrggvrogbbgrrvrgbggrbbvrbggbbrbgrvrvbbrbrrvvrbbbrvbrvgrgrrvgbgggrvgorrvorgrorgobgrrbrvbgvvobgorrrbrggbgogvrrbgrogvgvbbrorggrbogbvvrrrvvrbbrgrbrgobvgroggoorvororvbgbgbbobgvbrgbrrvovrrogvvrgrgrborvbrvbgrbggvobrbggvgvvrvgrrrvgvrrrgvgvrggrobvbrororvvbgbbbrrgrrrbgrrrborobrvbrrovrbrgrrborbggvvrrbvrorgobggorgrrvrgvvgoggbggbgobbvrrrbvggvrboborbgoooovbobrrrorgbovogogvvrrvvvrbbgvvvgvrvvgogbggrvrrooovoogvggrvorrbvrvgrrrgbrggrrrrbgovbgvrvvgbbrorbbrbgrggvgrvbvvbrbvrbbrgrgbrbrvvgovvbvvgbgrbrggvrrvrborvgrgggrbgvgvbboborgrogvrvrgooovbovrgvggvrrbbborbrvgbbvbrrbbrbgrbrvbgorgbbovggoggbrovgvbrvvvggrrbbrbrgvgvvobrbgrgrrgbvboorbbobbrvvvrrgrrrrogvvrvvvrvobbogrvboorbrbggvovbbbobbbrrgvvrvbobgorrrorrvrovbggroorrgbrbggggvrbrgvorrogvrbrrrvrvgbvvovgvgrgvrgvrrboobrggvgvroovrobvgbbgrgggrrrbrvrovvbgrgvogvvggvvrrvorvvgrgbvogrgrrvgbrvrrgorgorobrrgbvrgvvvrgvrvvrrrvoobo'
color_dict = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
distance = 0
position = 0
for i in range(len(day2_string)):
    step = 0
    if color_dict[day2_string[i]] > position:
        step = color_dict[day2_string[i]] - position
    elif color_dict[day2_string[i]] == position:
        step = 6
    else:
        step = color_dict[day2_string[i]] - position + 6
    distance = distance + step
    position = color_dict[day2_string[i]]
print(distance)


frequencies = Counter(day2_string)
new_string = ''
color_lst_v = ['r', 'v', 'b', 'g', 'y', 'o']
for i in color_lst_v:
    times = frequencies[i]
    new_string = new_string + i * times

distance2 = 0
position2 = 0
for i in range(len(new_string)):
    step = 0
    if color_dict[new_string[i]] > position2:
        step = color_dict[new_string[i]] - position2
    elif color_dict[new_string[i]] == position2:
        step = 6
    else:
        step = color_dict[new_string[i]] - position2 + 6
    distance2 = distance2 + step
    position2 = color_dict[new_string[i]]
print(distance2)
