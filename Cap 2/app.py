from vector_drawing import *

def add(v1,v2):
    return (v1[0] + v2[0], v1[1] + v2[1])

#Ex 2.2.4
#Exercises
#2.6

u = (-2,0)
v = (1.5,1.5)
w = (4,1)

result_sum = add(v,u)

print(result_sum)

result_sum_vw = add(v,w)
print(result_sum_vw)

result_sum_u_w = add(u,w)
print(result_sum_u_w)

result_u_v_w = add(result_sum, w)
print(result_u_v_w)

#2.7
def add2(*vectors):
    return (sum([v[0] for v in vectors]), sum([v[1] for v in vectors]))

#2.8
def translate(translation, vectors):
    return [add(translation, v) for v in vectors]

result_translate = translate((1,1), [(0,0), (0,1,), (-3,-3)])
print(result_translate)